"""S49 — Stage 2.11, regional pass G08 West, North and Central Europe, batch B1: polities starting before 900 (35).

Post-Roman Britain and Ireland (the Heptarchy, Welsh, Irish and Norse kingdoms, Strathclyde, Dál Riata, Scotland), Francia and
its partitions (Middle, West and East Francia, Lotharingia), the Burgundians, Soissons, Frisia, the steppe empires in Pannonia
(Huns, Avars), Samo, Carantania, Great Moravia, Bohemia, Hungary and medieval Norway. Spans checked against English Wikipedia.
Rules: S34 case note (legendary starts) with the S43 Sparta precedent, standards v1.7 (renaming / title change is not
re-proclamation), §3.2 (election, territorial growth, personal unions v1.15), R2 (external conquest), I5 (Rus model: a vassal
with its own house and administration continues; direct rule by the overlord ends it or makes a gap), §3.3/§3.3a (gaps).
Decisions are switches below (see notes/sessions/2026-11-06-S49-G08-B1.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S49_G08_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S49) -----------------------------------------------------------------------------------------
NOTES = True                  # D1: source and note on every B1 span; names; codes; small ruler fixes
STARTS = 'documented'         # D2 (standards v1.16, I4 case note S49): 'documented' = traditional starts kept only on a narrative
                              #     tradition about a possibly historical founder (Kent, Sussex, Wessex, Bernicia, Dál Riata, Gwynedd);
                              #     Essex, Mercia, East Anglia, Powys and Gwent start at their first attested ruler; genealogy-only rulers
                              #     removed; 'tradition' = keep every traditional start (the first S49 draft)
TITLES = 'merge'              # D3: change of title by the same regime (v1.7): Duchy + Kingdom of Bohemia (1198), Grand Principality +
                              #     Kingdom of Hungary (1000), East Francia + Holy Roman Empire (962), Gwynedd + Principality of Wales
                              #     (1216): 'merge'; 'separate' = status quo
GROWTH = 'merge'              # D4: same house, new name after growth or an election (§3.2, v1.7): West Francia + Kingdom of France (987,
                              #     election of Hugh Capet), Wessex + Kingdom of England (927), Bernicia + Northumbria (654): 'merge';
                              #     'separate' = status quo
VIKING = 'split'              # D5: external conquest (R2): Northumbria ends 867 and the Scandinavian Kingdom of York is a new polity
                              #     (876–954, gaps 927–939 and 944–947); Guthrum's Danish East Anglia is a new polity (880–917):
                              #     'split'; 'keep' = status quo
EAST_ANGLIA = 'light'         # D6a: Mercian direct rule 794–796 and 799–825: 'light' = gaps, one polity (no royal house is known after
                              #     c. 749, so §3.3 (1) is judged on the restored kingship, with historiography, criterion 4);
                              #     'strict' = the kingdom restored in 825 is a new polity (S28: established descent needed);
                              #     'keep' = no gaps
OVERLORDS = True              # D6b: Kent ends 785 (Offa's direct rule; later kings Mercian and West Saxon appointees); Mercia gap
                              #     656–658 (Oswiu's direct rule)
KENT_END = 785                # D6b: 785 (rec); 825 (West Saxon conquest)
DAL_RIATA = 843               # D7a: Dál Riata ends when Kenneth MacAlpin took the Pictish kingship (overlap with Scotland removed)
SCOTLAND_GAP = True           # D7b: gap 1304–1306 (Comyn's submission at Strathord to Robert I's coronation); Guardians added
GWYNEDD_GAP = True            # D8: gap 1081–1094 (Gruffudd ap Cynan imprisoned at Chester; Gwynedd held by the earls of Chester)
DUBLIN = 'end1052'            # D9a: gap 902–917 in all modes; 'end1052' = ends when Diarmait mac Máel na mBó took Dublin (later kings
                              #     installed by Leinster and Munster over-kings, I5 V1); 'keep' = to 1170
ISLES = 1079                  # D9b: 1079 = Godred Crovan (Kingdom of Mann and the Isles); gap 1098–1103 (Magnus Barelegs' direct
                              #     rule); None = keep 849
LEINSTER = 'keep'             # D9c: 'keep' = one polity to 1603 (the Mac Murchada Caomhánach kept the kingship in a rump kingdom);
                              #     'end1171' = ends at Diarmait's death (Strongbow, Henry II's lordship)
SOISSONS = 461                # D10a: 461 = Aegidius refused to recognise Libius Severus (I1); 457 = keep
LOTHARINGIA = 'end869'        # D10b: 'end869' = Lothair II's kingdom only (partitioned at Meerssen 870; Zwentibold an appointee of
                              #     his father, then royal dukes); 'gap' = second span 895–900 for Zwentibold; 'keep' = 855–959
AVARS = 796                   # D10c: 796 = the khagan submitted to Pepin; later khagans Frankish clients (I5 V1); 822 = keep
SAMO = 623                    # D10d: 623 = Samo chosen king (Fredegar); 631 = keep
STRATHCLYDE_END = 1018        # D10e: 1018 = last attested king (Owain Foel at Carham); 1054 = keep Máel Coluim; 1093 = keep
UNIONS = True                 # D11: personal unions of medieval Norway (Magnus the Good; Magnus Eriksson; Olaf and Margaret)
RELATIONS = True              # D12

d = Data('.', session='S49')
W = 'enwiki'
DIS = 'disputed'

B1 = ['P00198', 'P00199', 'P00205', 'P00206', 'P00209', 'P00214', 'P00215', 'P00217', 'P00218', 'P00223', 'P00225', 'P00230',
      'P00235', 'P00236', 'P00237', 'P00242', 'P00247', 'P00259', 'P00278', 'P00284', 'P00337', 'P00339', 'P00341', 'P00343',
      'P00347', 'P00348', 'P00356', 'P00184', 'P00256', 'P00272', 'P00285', 'P00335', 'P00338', 'P00355', 'P00367']
TOUCHED = ['P00398', 'P00438', 'P00429', 'P00552', 'P00442', 'P00566']      # B2 polities folded in here (D3, D4)
NEW = {}


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


def alive():
    return {p['polity_id'] for p in d.t['polities']}


def phase_of(pid, i=0):
    return d.phases(pid)[i]['phase_id']


def drop(pid, name, start, why):
    d.delete_ruler(rid(pid, name, start), source=W, reason=why)


def prune(pid, why):
    """Rulers wholly outside the spans are deleted; rows crossing a span edge are clipped (A.7)."""
    sp = [(int(s['start']), d._end(s['end'])) for s in d.spans(pid)]
    for r in list(d.out_of_span_rulers(pid)):
        a = int(r['start']) if r['start'] else int(r['end'])
        b = d._end(r['end']) if r['end'] else a
        hit = [(s, e) for s, e in sp if a <= e and b >= s]
        if not hit:
            d.delete_ruler(r['ruler_id'], source=W, reason=why)
            continue
        s, e = hit[0]
        ch = {}
        if a < s:
            ch['start'] = s
        if b > e:
            ch['end'] = e
        d.set_ruler(r['ruler_id'], source=W, reason='clipped to the span (A.7). ' + why, **ch)


def join_rows(pid, name, first_start, second_start, why):
    """One tenure recorded twice across a merge: keep the first row, extend it, delete the second."""
    a, b = rid(pid, name, first_start), rid(pid, name, second_start)
    end = next(r['end'] for r in d.t['rulers'] if r['ruler_id'] == b)
    d.set_ruler(a, end=end, source=W, reason=why)
    d.delete_ruler(b, source=W, reason='same tenure as ' + a + ' (merged polities)')


def start_at(pid, year, precision='circa', certainty='', why=''):
    """Move a polity's start (S34/S43); rows ending before it are removed, rows crossing it clipped."""
    kw = {'start': year, 'start_precision': precision}
    if certainty:
        kw['certainty'] = certainty
    for r in list(d.rulers(pid)):
        if r['end'] and int(r['end']) <= year and r['start'] and int(r['start']) < year:
            d.delete_ruler(r['ruler_id'], source=W, reason=why or f'before the documented start ({year})')
    span(pid, 1, drop_phases=True, **kw)
    prune(pid, why or f'before the documented start ({year})')


def merge_into(keep, absorb, en, zh, why='one polity across a change of title or name by the same regime (v1.7)'):
    d.merge(keep, absorb, source=W, reason_en=en, reason_zh=zh)
    d.join_spans(keep, source=W, reason=why)


# ---- D1 small fixes ------------------------------------------------------------------------------------------------------
if NOTES:
    d.add_term('countries', id='IMN', en='Isle of Man', zh='马恩岛', is_current='true', source=W,
               note_en='Crown Dependency; ISO 3166-1 code IMN', note_zh='英国王室属地；ISO 3166-1代码IMN')
    d.add_term('titles', id='title.guardian', en='Guardian', zh='护国者', gender='n', source=W,
               note_en='Guardian of the Kingdom of Scotland (regency in the king\'s absence, 1286–1292, 1297–1304)',
               note_zh='苏格兰王国护国者（国王缺位时之摄政，1286—1292年、1297—1304年）')
    # Strathclyde: Ceretic (Coroticus) is attested by St Patrick's letter (mid-5th century); the 410 start had no basis
    span('P00205', start=450, start_precision='circa')
    d.set_ruler(rid('P00205', 'Ceretic Guletic', 410), start=450, end=450, start_precision='circa', end_precision='circa',
                source=W, reason='flourished c. 450 (letter of St Patrick to the soldiers of Coroticus)',
                note_en='Coroticus of St Patrick\'s letter; reign dates unknown', note_zh='即圣帕特里克书信中的科罗提库斯；在位年代不详')
    d.set_ruler(rid('P00184', 'Balamber', 370), certainty=DIS, source=W, reason='known only from Jordanes; possibly fictional',
                note_en='Known only from Jordanes; possibly fictional', note_zh='仅见于约尔达内斯记载，或为虚构')
    # Carantania: the last princes before the Frankish counts (Conversio Bagoariorum et Carantanorum)
    d.set_ruler(rid('P00285', 'Valtunk', 772), end=788, end_precision='circa', source=W, reason='flourished 772–788')
    d.add_ruler('P00285', role='monarch', title_id='title.prince', name_en='Pribislav', name_zh='普里比斯拉夫', start=788, end=799,
                start_precision='circa', end_precision='circa', source=W,
                reason='flourished 788–799; followed by Semika, Stojmir and Etgar (early 9th century, dates unknown)',
                note_en='Followed by Semika, Stojmir and Etgar (early 9th century; dates unknown)',
                note_zh='其后为塞米卡、斯托伊米尔与埃特加尔（9世纪初；年代不详）')
    # Powys, Munster, Leinster: the span starts at the first listed ruler
    for pid, y in (('P00209', 430), ('P00198', 453), ('P00199', 446)):
        span(pid, start=y, start_precision='circa')

# ---- D2 traditional starts --------------------------------------------------------------------------------------------------
# Standards v1.16 I4 case note (S49, Xuhui). Kept: traditional start on a narrative tradition about a possibly historical founder.
KEPT = ('P00217', 'P00223', 'P00235', 'P00242', 'P00230', 'P00215', 'P00205', 'P00184')   # Kent, Sussex, Wessex, Bernicia, Dál Riata, Gwynedd, Strathclyde, Huns
MOVED = {  # genealogy or legend before the first attested ruler: polity -> (start, first attested ruler, his row start, set row start)
    'P00236': (604, 'Sæberht', 604, None),        # Essex: Æscwine and Sledd are known only from the East Saxon genealogy
    'P00237': (606, 'Cearl', 606, None),          # Mercia: Icel, Cnebba, Cynewald, Creoda, Pybba from genealogies (Creoda's dates are
                                                  #   later conjecture, Yorke); Cearl is the first king named by Bede
    'P00259': (599, 'Rædwald', 616, 599),         # East Anglia: Wuffa and Tytil are named by Bede only as Rædwald's ancestors
    'P00209': (600, 'Cynan Garwyn', 610, 600),    # Powys: the house of Gwrtheyrn is semi-legendary (Cadell's rise is a miracle story)
    'P00214': (560, 'Tewdrig', 560, None),        # Gwent: Ynyr Gwent and Caradog Freichfras are semi-legendary (11th-century records),
}                                                 #   Erb known from pedigrees; Tewdrig and Meurig from the Book of Llandaff
GENEALOGY_ROWS = {  # rulers known only from genealogies inside a kept span (case note 3)
    'P00217': [('Octa', 512)],
    'P00215': [('Einion Yrth ap Cunedda', 470)],
    'P00205': [('Dyfnwal Hen', 450), ('Erbin', 475), ('Cinuit', 480), ('Gereint', 485), ('Tutagual', 490), ('Caw', 495),
               ('Domgal', 501), ('Clinoch', 508), ('Cinbelin', 540)],
}
if STARTS == 'documented':
    for pid, (y, who, rs, new_rs) in MOVED.items():
        r = rid(pid, who, rs)
        if new_rs:
            d.set_ruler(r, start=new_rs, start_precision='circa', source=W, reason=f'reign from c. {new_rs}')
        for x in list(d.rulers(pid)):
            if x['ruler_id'] != r and x['start'] and int(x['start']) < y:
                d.delete_ruler(x['ruler_id'], source=W, reason='known only from genealogy or legend, before the first attested ruler '
                               f'({who}); I4 case note S49')
        span(pid, start=y, start_precision='circa', certainty=DIS if pid in ('P00209', 'P00214', 'P00237') else '', drop_phases=True)
    for pid, rows in GENEALOGY_ROWS.items():
        for n, st in rows:
            drop(pid, n, st, 'known only from royal genealogies; not entered (I4 case note S49, as Bunyoro S36)')
    if 'P00205' in GENEALOGY_ROWS:
        d.set_ruler(rid('P00205', 'Tutagual II', 559), source=W, reason='Tutagual, father of Rhydderch, is named by Adomnán',
                    note_en='Named by Adomnán as father of Rhydderch', note_zh='阿多姆南载其为里德尔赫之父')
for pid in KEPT:
    span(pid, start_precision='circa', certainty=DIS)
for pid in ('P00198', 'P00199', 'P00247', 'P00278', 'P00285', 'P00335', 'P00355', 'P00367', 'P00356', 'P00225'):
    span(pid, start_precision='circa')

# ---- D5 Viking conquests: Northumbria / Kingdom of York (before the merges, so the split works on the legacy IDs) ------------
if VIKING == 'split':
    york = d.split('P00284', 867, new={'name_en': 'Kingdom of York', 'name_zh': '约克王国', 'founder_en': 'Halfdan Ragnarsson',
                                       'founder_zh': '哈夫丹·拉格纳松'}, link='',
                   reason_en='the Great Heathen Army took York (866–867) and killed Osberht and Ælla; Halfdan shared out the land of '
                             'the Northumbrians (876): an external conquest (R2)',
                   reason_zh='异教徒大军攻占约克（866—867年），杀奥斯伯特与埃拉；哈夫丹瓜分诺森布里亚土地（876年）：外部征服（R2）', source=W)
    NEW['york'] = york
    for name, s, why in (('Ecgberht I', 867, 'client king of the Norse at York (I2); then ruled north of the Tyne'),
                         ('Ricsige', 872, 'English king north of the Tyne after the revolt of 872; not a king of York'),
                         ('Æthelstan', 927, 'king of the English; York annexed 927–939 (gap)')):
        drop(york, name, s, why)
    span(york, start=876, drop_phases=True)
    d.set_ruler(rid(york, 'Halfdan Ragnarsson', 875), start=876, source=W, reason='ruled York directly from 876 (ASC)')
    d.add_gap(york, last_year=927, resume_year=939, source=W, reason_en='Æthelstan conquered York (927); retaken after his death')
    d.add_gap(york, last_year=944, resume_year=947, source=W, reason_en='Edmund expelled Olaf Sihtricson and Ragnall (944)')
    for i, (en, zh) in enumerate((('Danish kings of York', '约克丹麦诸王'), ('Uí Ímair kings', '伊瓦尔家族诸王'),
                                  ('Eric Bloodaxe and Olaf Sihtricson', '血斧埃里克与奥拉夫·西赫特里克松'))):
        d.set_phase(phase_of(york, i), name_en=en, name_zh=zh, source=W, reason='phase of the Kingdom of York')
    # East Anglia under the Danes: Guthrum's kingdom from 880 (applied after D6a below)

# ---- D6 overlords: Kent, Mercia, East Anglia ---------------------------------------------------------------------------------
if OVERLORDS:
    span('P00217', end=KENT_END, drop_phases=True)
    prune('P00217', f'after {KENT_END}: Mercian or West Saxon kings and appointees, not kings of an independent Kent (I5 V1)')
    drop('P00237', 'Oswiu of Northumbria', 655, 'king of Northumbria; ruled Mercia directly 656–658 (gap)')
    d.add_gap('P00237', last_year=656, resume_year=658, source=W,
              reason_en='Oswiu of Northumbria took direct control of Mercia after Peada\'s murder; Wulfhere restored (658)')

EA = 'P00259'
if EAST_ANGLIA in ('light', 'strict'):
    drop(EA, 'Offa of Mercia', 794, 'king of Mercia; ruled East Anglia directly 794–796 (gap)')
    for n, s in (('Coenwulf of Mercia', 800), ('Ceolwulf of Mercia', 821), ('Beornwulf of Mercia', 823)):
        drop(EA, n, s, 'king of Mercia; Mercian direct rule of East Anglia c. 799–825 (gap)')
    d.set_ruler(rid(EA, 'Eadwald', 796), end=799, end_precision='circa', source=W, reason='suppressed by Coenwulf c. 798/799')
    d.set_ruler(rid(EA, 'Æthelstan', 827), start=825, source=W, reason='led the rebellion that restored independence (825)')
    d.add_gap(EA, last_year=794, resume_year=796, source=W, reason_en='Offa executed Æthelberht II and took the kingdom')
    d.add_gap(EA, last_year=799, resume_year=825, source=W, reason_en='Coenwulf suppressed Eadwald; Mercian kings ruled directly')
    for y_, en_, zh_ in ((796, 'Eadwald\'s Revival', '埃德瓦尔德复兴'), (825, 'Restored Kingdom and Danish Conquest', '复国与丹麦征服')):
        for ph_ in d.phases(EA):
            if ph_['start'] == str(y_):
                d.set_phase(ph_['phase_id'], name_en=en_, name_zh=zh_, source=W, reason='phase after a gap')
if VIKING == 'split':
    for n, s in (('Oswald', 869), ('Æthelred II', 875)):
        drop(EA, n, s, 'known from coins; ruled under the Danes who held East Anglia from 869 (I2)')
    d.set_ruler(rid(EA, 'Guthrum', 878), start=880, source=W, reason='the Danish army settled East Anglia in 880 (ASC)')
    d.add_gap(EA, last_year=869, resume_year=880, source=W, reason_en='Danish conquest (869)')
    dea = d.split(EA, 880, new={'name_en': 'Kingdom of East Anglia', 'name_zh': '东盎格利亚王国', 'qualifier_en': 'Danish',
                                'qualifier_zh': '丹麦', 'founder_en': 'Guthrum', 'founder_zh': '古斯鲁姆'}, link='',
                  reason_en='Guthrum\'s Danish army settled East Anglia (880): an external conquest (R2)',
                  reason_zh='古斯鲁姆之丹麦军定居东盎格利亚（880年）：外部征服（R2）', source=W)
    NEW['danish_ea'] = dea
    span(dea, end=917, drop_phases=True)
    prune(dea, 'the Danes of East Anglia submitted to Edward the Elder (917)')
    d.set_phase(phase_of(dea), name_en='Danish Kingdom of East Anglia', name_zh='丹麦人之东盎格利亚王国', source=W)
if EAST_ANGLIA == 'strict':
    rea = d.split(EA, 825, new={'name_en': 'Kingdom of East Anglia', 'name_zh': '东盎格利亚王国', 'qualifier_en': 'Restored',
                                'qualifier_zh': '复国', 'founder_en': 'Æthelstan', 'founder_zh': '埃塞尔斯坦'}, link='',
                  reason_en='independence restored by Æthelstan (825), whose descent from the earlier kings is unknown (S28)',
                  reason_zh='埃塞尔斯坦恢复独立（825年），其与前代王室之世系不明（S28）', source=W)
    NEW['restored_ea'] = rea

# ---- D3 changes of title (v1.7) -----------------------------------------------------------------------------------------------
if TITLES == 'merge':
    merge_into('P00355', 'P00552', 'Ottokar I received the hereditary royal title (1198, confirmed 1212): a change of title by the '
               'Přemyslid duchy (v1.7)', '奥托卡一世获世袭王号（1198年，1212年确认）：普热米斯尔公国之称号变更（v1.7）')
    d.set_polity('P00355', name_en='Kingdom of Bohemia', name_zh='波希米亚王国', source=W)
    merge_into('P00367', 'P00442', 'Grand Prince Stephen was crowned king (1000/1001): a change of title by the Árpád state (v1.7)',
               '大公伊什特万加冕为王（1000/1001年）：阿尔帕德国家之称号变更（v1.7）')
    d.set_polity('P00367', name_en='Kingdom of Hungary', name_zh='匈牙利王国', source=W)
    merge_into('P00338', 'P00429', 'Otto I, king of East Francia since 936, was crowned emperor (962): a change of title by the same '
               'kingdom and house (v1.7, as Qin in S47)', '奥托一世自936年为东法兰克国王，962年加冕为皇帝：同一王国与王朝之称号变更（v1.7，同S47之秦）')
    d.set_polity('P00338', name_en='Holy Roman Empire', name_zh='神圣罗马帝国', source=W)
    # Gwynedd and the Principality of Wales (1216–1283) shared their princes: the overlap is cut before the merge
    span('P00215', end=1216, drop_phases=True)
    for n, s in (('Llywelyn ab Iorwerth', 1216), ('Dafydd ap Llywelyn', 1240), ('Llywelyn ap Gruffudd', 1255)):
        drop('P00566', n, s, 'same reign as the row of the prince of Gwynedd (one polity, v1.7)')
    merge_into('P00215', 'P00566', 'the princes of Gwynedd took the title of Prince of Wales (Aberdyfi 1216; Treaty of Montgomery '
               '1267): one regime under a new title (v1.7)', '圭内斯诸亲王取威尔士亲王之号（1216年阿伯迪菲会议；1267年蒙哥马利条约）：同一政权更换称号（v1.7）')
    d.set_polity('P00215', name_en='Principality of Wales', name_zh='威尔士亲王国', source=W)
    d.set_ruler(rid('P00215', 'Llywelyn ap Gruffudd', 1246), source=W, reason='prince of Gwynedd from 1246; Prince of Wales '
                '(recognised 1267)', note_en='Shared Gwynedd with Owain Goch until 1255; Prince of Wales (Treaty of Montgomery, 1267)',
                note_zh='1255年前与欧文·戈赫分治圭内斯；威尔士亲王（1267年蒙哥马利条约）')

# ---- D4 growth and election (§3.2, v1.7) ---------------------------------------------------------------------------------------
if GROWTH == 'merge':
    merge_into('P00339', 'P00438', 'Hugh Capet was elected king of the West Franks (987): a new house installed by the realm\'s own '
               'process (§3.2); West Francia "constitutes the initial stage of the Kingdom of France"',
               '于格·卡佩当选西法兰克国王（987年）：经王国自身程序立新王朝（§3.2）；西法兰克为法兰西王国之初始阶段',
               why='one kingdom across the election of a new house (§3.2)')
    d.set_polity('P00339', name_en='Kingdom of France', name_zh='法兰西王国', source=W)
    merge_into('P00235', 'P00398', 'Æthelstan, king of the Anglo-Saxons, took York (927) and the title King of the English: the West '
               'Saxon kingdom grown into England under the same house (§3.2, v1.7; as Sardinia–Italy in S47)',
               '“盎格鲁-撒克逊人之王”埃塞尔斯坦取约克（927年）并称“英格兰人之王”：西撒克逊王国在同一王朝下扩展为英格兰（§3.2、v1.7，同S47撒丁—意大利）',
               why='one kingdom across territorial growth and a new title (§3.2, v1.7)')
    d.set_polity('P00235', name_en='Kingdom of England', name_zh='英格兰王国', qualifier_en='Wessex', qualifier_zh='威塞克斯王朝',
                 source=W)
    join_rows('P00235', 'Æthelstan', 924, 927, 'one reign: King of the Anglo-Saxons, then of the English (927)')
    merge_into('P00242', 'P00284', 'Oswiu of Bernicia took Deira for good (654/655): Northumbria is Bernicia grown under the same '
               'house (§3.2, v1.7)', '伯尼西亚之奥斯维乌永久据有德伊勒（654/655年）：诺森布里亚即同一王朝下扩展之伯尼西亚（§3.2、v1.7）',
               why='one kingdom across territorial growth and a new name (§3.2, v1.7)')
    d.set_polity('P00242', name_en='Kingdom of Northumbria', name_zh='诺森布里亚王国', founder_en='Ida', founder_zh='伊达', source=W)
    join_rows('P00242', 'Oswiu', 642, 654, 'one reign: king of Bernicia, of all Northumbria from 654')
NORTHUMBRIA = 'P00242' if GROWTH == 'merge' else 'P00284'
ENGLAND = 'P00235' if GROWTH == 'merge' else 'P00398'
FRANCE = 'P00339' if GROWTH == 'merge' else 'P00438'
GERMANY = 'P00338' if TITLES == 'merge' else 'P00429'
WALES = 'P00215' if TITLES == 'merge' else 'P00566'

# ---- D7 Dál Riata, Scotland ----------------------------------------------------------------------------------------------------
if DAL_RIATA:
    span('P00230', end=DAL_RIATA, end_precision='circa', drop_phases=True)
    prune('P00230', 'Kenneth MacAlpin became king of the Picts (c. 843): the Kingdom of Alba')
if SCOTLAND_GAP:
    G = 'title.guardian'
    for en, zh, a, b, note_en, note_zh in (
            ('William Wallace', '威廉·华莱士', 1297, 1298, 'Guardian after Stirling Bridge (with Andrew Moray, d. 1297)', '斯特灵桥之战后任护国者（与安德鲁·莫里同任，后者卒于1297年）'),
            ('Robert the Bruce', '罗伯特·布鲁斯', 1298, 1300, 'Joint Guardian with John Comyn (and Bishop Lamberton from 1299)', '与约翰·科明共任护国者（1299年起兰伯顿主教亦同任）'),
            ('John Comyn', '约翰·科明', 1298, 1304, 'Guardian, jointly with Bruce, Lamberton, Umfraville and Soules; submitted at Strathord (1304)', '护国者，先后与布鲁斯、兰伯顿、昂弗拉维尔、苏尔斯共任；1304年于斯特拉索德降英'),
            ('John de Soules', '约翰·德·苏尔斯', 1301, 1304, 'Guardian in King John\'s name', '以约翰王之名任护国者')):
        d.add_ruler('P00341', role='regent', title_id=G, name_en=en, name_zh=zh, start=a, end=b, source=W, note_en=note_en,
                    note_zh=note_zh, reason='Guardians of Scotland governed in John Balliol\'s name (A.3, effective regents)')
    d.add_gap('P00341', last_year=1304, resume_year=1306, source=W,
              reason_en='English rule after the Guardians\' submission (Strathord, 1304) until Robert I\'s coronation (1306)')

# ---- D8 Gwynedd 1081–1094 --------------------------------------------------------------------------------------------------------
if GWYNEDD_GAP:
    g = rid('P00215', 'Gruffudd ap Cynan', 1081)
    d.set_ruler(g, end=1081, source=W, reason='captured by the earls of Chester and Shrewsbury after Mynydd Carn (1081)')
    d.add_ruler('P00215', role='monarch', title_id='title.king', name_en='Gruffudd ap Cynan', name_zh=next(
        r['name_zh'] for r in d.t['rulers'] if r['ruler_id'] == g), start=1094, end=1137, source=W,
        reason='free by 1094; regained the throne in the Welsh revolt of 1094–1098',
        note_en='Imprisoned at Chester 1081–c. 1093; regained Gwynedd in the revolt of 1094', note_zh='1081年至约1093年囚于切斯特；1094年起义中收复圭内斯')
    d.add_gap('P00215', last_year=1081, resume_year=1094, source=W,
              reason_en='Gruffudd ap Cynan imprisoned; Hugh of Chester and Robert of Rhuddlan held Gwynedd')

# ---- D9 Irish and Norse kingdoms ---------------------------------------------------------------------------------------------------
d.add_gap('P00347', last_year=902, resume_year=917, source=W, reason_en='the Norse were expelled from Dublin (902)')
if DUBLIN == 'end1052':
    drop('P00347', 'Murchad mac Diarmata', 1052, 'son of the king of Leinster, installed when his father took Dublin (1052)')
    span('P00347', 2, end=1052, drop_phases=True)
    prune('P00347', 'after 1052 the kings of Dublin were installed by the over-kings of Leinster and Munster (I5 V1)')
if LEINSTER == 'end1171':
    span('P00199', end=1171, drop_phases=True)
    prune('P00199', 'after 1171 Leinster was a lordship of Strongbow under Henry II')
if ISLES:
    I_ = 'P00343'
    drop(I_, 'Amlaíb Cuarán', 941, 'king of Dublin and York; not recorded as king of the Isles')
    span(I_, start=ISLES, start_precision='', drop_phases=True)
    ph = d.phases(I_)
    if len(ph) > 1 and ph[0]['start'] == ph[0]['end']:
        d.absorb_phase(ph[1]['phase_id'], source=W, reason='the first phase shrank to one year with the new start (1079)')
        d.set_phase(ph[0]['phase_id'], name_en='Crovan Kingdom of Mann and the Isles', name_zh='克罗万王朝之马恩与群岛王国', source=W)
    drop(I_, 'Magnus Barelegs', 1098, 'king of Norway; ruled the Isles directly 1098–1103 with his son Sigurd (gap)')
    d.set_ruler(rid(I_, 'Olaf I', 1103), start=1113, start_precision='circa', source=W,
                reason='reigned c. 1112/1113–1153 (Chronicle of Mann); a regent from Munster in 1111')
    d.add_ruler(I_, role='monarch', title_id='title.king', name_en='Lagmann Godredsson', name_zh='拉格曼·戈德雷德松', start=1103,
                end=1110, source=W, reason='eldest son of Godred Crovan; restored after Norwegian rule',
                note_en='Possibly also 1095–1098', note_zh='或亦于1095—1098年在位')
    d.add_gap(I_, last_year=1098, resume_year=1103, source=W,
              reason_en='Magnus Barelegs of Norway conquered the Isles; his son Sigurd ruled them until 1103')

# ---- D10 continental ---------------------------------------------------------------------------------------------------------------
if SOISSONS == 461:
    span('P00218', start=461)
if LOTHARINGIA in ('end869', 'gap'):
    span('P00348', end=900 if LOTHARINGIA == 'gap' else 869, drop_phases=True)
    if LOTHARINGIA == 'gap':
        d.add_gap('P00348', last_year=869, resume_year=895, source=W, reason_en='partitioned between East and West Francia (Meerssen, 870)')
    prune('P00348', 'after 900 royal dukes of Lotharingia under East or West Francia (I5 V1)' if LOTHARINGIA == 'gap'
          else 'after 869: partitioned at Meerssen (870); Zwentibold (895–900) a sub-king appointed by his father Arnulf, then royal dukes (I5 V1)')
if AVARS == 796:
    for n, s in (('Theodorus', 796), ('Abraham', 805), ('Isaac', 811)):
        drop('P00256', n, s, 'Frankish client khagan after 796 (I5 V1)')
    span('P00256', end=796, drop_phases=True)
if SAMO == 623:
    span('P00272', start=623, start_precision='circa')
    d.set_ruler(rid('P00272', 'Samo', 631), start=623, start_precision='circa', source=W,
                reason='Fredegar: went to the Slavs in Chlothar II\'s 40th year (623/624) and reigned 35 years')
if STRATHCLYDE_END != 1093:
    span('P00205', end=STRATHCLYDE_END, end_precision='circa', certainty=DIS, drop_phases=True)
    prune('P00205', 'after the last attested king; the kingdom was absorbed by Alba in the 11th century')

# ---- D11 personal unions (v1.15) --------------------------------------------------------------------------------------------------
if UNIONS:
    NOR, DEN, SWE = 'P00356', 'P00409', 'P00432'
    d.add_union('Norway and Denmark (Magnus the Good)', '挪威—丹麦联合（善良的马格努斯）', [(NOR, 1042, 1047), (DEN, 1042, 1047)],
                source=W, note_en='Magnus I of Norway became king of Denmark under his treaty with Harthacnut; at his death Denmark passed to '
                                  'Sweyn Estridsen and Norway to Harald Hardrada.',
                note_zh='挪威马格努斯一世依与哈撒克努特之约成为丹麦国王；其卒后丹麦归斯韦恩·埃斯特里德森，挪威归哈拉尔·哈德拉达。')
    d.add_union('Norway and Sweden (Magnus Eriksson)', '挪威—瑞典联合（马格努斯·埃里克松）', [(NOR, 1319, 1343), (SWE, 1319, 1343)],
                source=W, note_en='Magnus Eriksson inherited Norway and was elected king of Sweden (1319); Norway passed to his son '
                                  'Haakon VI in 1343 (Magnus kept a share there until 1355).',
                note_zh='马格努斯·埃里克松继承挪威并当选瑞典国王（1319年）；1343年挪威归其子哈康六世（马格努斯至1355年仍分治部分）。')
    d.add_union('Denmark and Norway (Olaf and Margaret)', '丹麦—挪威联合（奥拉夫与玛格丽特）', [(NOR, 1380, 1397), (DEN, 1380, 1397)],
                source=W, note_en='Olaf, king of Denmark from 1376, inherited Norway (1380); his mother Margaret ruled both after 1387 '
                                  'until the Kalmar Union (1397).',
                note_zh='1376年起为丹麦国王之奥拉夫继承挪威（1380年）；1387年后其母玛格丽特统治两国，至卡尔马联合（1397年）。')

live = alive()

# ---- D1 notes, names, codes ----------------------------------------------------------------------------------------------------------
GAPS = {   # (polity, resume year): (cause en, cause zh, rest en, rest zh)
    ('P00237', 658): ('Oswiu of Northumbria\'s direct rule', '诺森布里亚之奥斯维乌直接统治',
                      'Penda\'s son Wulfhere was raised to the throne by the Mercian nobles and drove out the Northumbrians.',
                      '彭达之子伍尔夫希尔为麦西亚贵族拥立，逐诺森布里亚人。'),
    ('P00259', 796): ('Offa of Mercia\'s direct rule', '麦西亚国王奥法直接统治',
                      'Eadwald revived the kingship after Offa\'s death; Coenwulf suppressed him c. 799.',
                      '奥法死后埃德瓦尔德恢复王位；约799年为琴伍尔夫所平。'),
    ('P00259', 825): ('Mercian kings ruled East Anglia directly', '麦西亚诸王直接统治东盎格利亚',
                      'Æthelstan\'s rebellion restored independence and killed King Beornwulf of Mercia. His descent is unknown, as is that of '
                      'every East Anglian king after the Wuffings (c. 749); the kingdom is treated as continuous, as in the references.',
                      '埃塞尔斯坦起兵恢复独立，并杀麦西亚国王贝奥恩伍尔夫。其世系不明，乌芬加王朝（约749年）之后诸王世系皆不明；依参考文献视为同一王国延续。'),
    ('P00341', 1306): ('English rule after the Guardians submitted at Strathord', '护国者于斯特拉索德降英后英格兰统治',
                       'Robert the Bruce, heir of the royal line through David I, was crowned at Scone; the kingdom, its title and law continued (§3.3).',
                       '经大卫一世承王统之罗伯特·布鲁斯于斯昆加冕；王国、称号与法律延续（§3.3）。'),
    ('P00215', 1094): ('Gruffudd ap Cynan imprisoned at Chester; the earls of Chester held Gwynedd', '格鲁菲德·阿普·基南囚于切斯特，切斯特伯爵据圭内斯',
                       'Gruffudd, of the line of Rhodri Mawr, escaped and recovered the kingdom in the Welsh revolt of 1094.',
                       '属罗德里大王世系之格鲁菲德脱逃，于1094年威尔士起义中收复王国。'),
    ('P00347', 917): ('the Norse expelled by the kings of Brega and Leinster', '北欧人为布雷加与伦斯特诸王所逐',
                      'Sihtric Cáech, grandson of Ímar (Uí Ímair), retook Dublin.', '伊瓦尔之孙西赫特里克·卡厄赫（伊瓦尔家族）收复都柏林。'),
    ('P00343', 1103): ('Magnus Barelegs of Norway and his son Sigurd ruled the Isles', '挪威赤脚王马格努斯及其子西居尔统治群岛',
                       'Godred Crovan\'s son Lagmann returned; the Crovan dynasty ruled under Norwegian overlordship.',
                       '戈德雷德·克罗万之子拉格曼复位；克罗万王朝在挪威宗主权下统治。'),
}
if VIKING == 'split':
    GAPS[(NEW['york'], 939)] = ('Æthelstan\'s conquest of York', '埃塞尔斯坦征服约克',
                                'Olaf Guthfrithson of the Uí Ímair, the house of Sihtric Cáech, retook York after Æthelstan\'s death.',
                                '与西赫特里克·卡厄赫同属伊瓦尔家族之奥拉夫·古斯弗里松于埃塞尔斯坦死后收复约克。')
    GAPS[(NEW['york'], 947)] = ('Edmund\'s rule of York', '埃德蒙统治约克',
                                'the Northumbrians and Archbishop Wulfstan took Eric Bloodaxe as king; the York kingship was elective among '
                                'Norse claimants (§3.2), so the kingdom is treated as continuing.',
                                '诺森布里亚人与伍尔夫斯坦大主教立血斧埃里克为王；约克王位在北欧诸王位请求者中选立（§3.2），故视为延续。')
if LOTHARINGIA == 'gap':
    GAPS[('P00348', 895)] = ('partition between East and West Francia (Meerssen, 870)', '东西法兰克瓜分（墨尔森条约，870年）',
                             'Arnulf made his son Zwentibold king of Lotharingia; he was killed in 900.', '阿努尔夫立其子兹文提博尔德为洛塔林吉亚国王，900年被杀。')

NOTE = {
    'P00198': ('Óengus mac Nad Froích, first Christian king of Munster in the annals, c. 453. Ends 1118: the Treaty of Glanmire divided '
               'Munster between Desmond (MacCarthy) and Thomond (O\'Brien).',
               '据编年史，芒斯特首位基督徒国王奥恩古斯约453年即位。1118年终：格兰迈尔条约分芒斯特为德斯蒙德（麦卡锡）与托蒙德（奥布赖恩）。'),
    'P00199': ('Kings of the Laigin from Crimthann mac Énnai (d. 483); earlier kings are legendary. After the Norman invasion (1169–1171) '
               'Strongbow held most of Leinster; the Mac Murchada Caomhánach kept the kingship in a rump kingdom in the south-east, poorly '
               'recorded 1175–1282, until Domhnall Spáinneach submitted (1603).' if LEINSTER == 'keep' else
               'Kings of the Laigin from Crimthann mac Énnai (d. 483); earlier kings are legendary. Ends 1171: Diarmait Mac Murchada died '
               'and Strongbow succeeded by marriage, under Henry II\'s lordship. The Mac Murchada Caomhánach kingship (to 1603) is a Stage 7 candidate.',
               '伦斯特诸王自克里蒙·麦克恩纳伊（卒于483年）起；更早诸王属传说。诺曼入侵（1169—1171年）后斯特朗博据伦斯特大部；麦克默罗·卡瓦纳家族于东南残存王国保持王位，'
               '1175—1282年记载稀少，至1603年多姆纳尔·斯帕因尼克降英。' if LEINSTER == 'keep' else
               '伦斯特诸王自克里蒙·麦克恩纳伊（卒于483年）起；更早诸王属传说。1171年终：迪亚尔马特·麦克默罗卒，斯特朗博以婚姻继之，受亨利二世宗主。'
               '麦克默罗·卡瓦纳家族王位（至1603年）列第7阶段候选。'),
    'P00205': ('The Britons of Alt Clut (Dumbarton); Ceretic (Coroticus) is attested by St Patrick c. 450. After the Norse sack of Dumbarton '
               '(870) the kingdom was centred on Govan and grew south as Cumbria. Owain Foel, the last attested king, fought at Carham (1018); '
               'afterwards the kingdom was absorbed by Alba.' + (' Máel Coluim, "son of the king of the Cumbrians" (1054), may have been a later king.'
               if STRATHCLYDE_END == 1018 else ''),
               '阿尔特克鲁特（敦巴顿）不列颠人王国；凯雷蒂克（科罗提库斯）约450年见于圣帕特里克书信。870年北欧人攻破敦巴顿后，王国以戈万为中心并南扩为坎布里亚。'
               '末位可考国王欧文·弗尔参与卡勒姆之战（1018年）；此后王国并入阿尔巴。' + ('“坎布里亚国王之子”马厄尔·科鲁伊姆（1054年）或为其后之王。'
               if STRATHCLYDE_END == 1018 else '')),
    'P00206': ('Gundahar\'s Burgundians were Roman foederati on the Rhine (from 411/413); destroyed by Aetius and the Huns (436) and '
               'resettled in Sapaudia (443) under Gundioc, whose descent from Gundahar is uncertain (the Burgundian law code lists him among '
               'the royal predecessors); the references treat 411–534 as one kingdom. Ends 534: Frankish conquest.',
               '贡塔尔之勃艮第人自411/413年为莱茵河畔之罗马同盟者；436年为埃提乌斯与匈人所灭，443年在贡迪奥克率领下迁居萨保迪亚；贡迪奥克与贡塔尔之世系不明'
               '（勃艮第法典列其为先王之一），参考文献视411—534年为同一王国。534年终：法兰克征服。'),
    'P00209': ('Powys from its first listed king (c. 430; early kings known from genealogies). From 855 it was held by Rhodri Mawr, heir of '
               'Cyngen through his mother, and by kings of his line and of Deheubarth; Bleddyn ap Cynfyn founded the Mathrafal line (1063). '
               'Ends 1160: Madog ap Maredudd\'s death; divided into Powys Fadog and Powys Wenwynwyn.',
               '波伊斯自首位列名国王（约430年；早期诸王见于谱系）起。855年起由经母系继承基恩根之罗德里大王及其后裔与德赫巴思诸王领有；布莱迪恩·阿普·基恩芬开创马斯拉法尔王系（1063年）。'
               '1160年终：马多格·阿普·马雷杜德卒，分为北波伊斯与南波伊斯。'),
    'P00214': ('Gwent from its traditional founders (early kings known from genealogies and the Llandaff charters); often joined with '
               'Glywysing as Morgannwg. Gruffydd ap Llywelyn held it 1055–1063. Normans overran lowland Gwent from c. 1070; end date approximate.',
               '格温特自传统始祖起（早期诸王见于谱系与兰达夫特许状）；常与格利维辛合为莫根努格。1055—1063年属格鲁菲德·阿普·卢埃林。约1070年起诺曼人占领格温特低地；终年为约数。'),
    'P00215': ('Kingdom of Gwynedd from Cunedda (traditional, c. 450); Maelgwn is the first king attested by a contemporary (Gildas).'
               if STARTS in ('tradition', 'documented') else 'Kingdom of Gwynedd from Maelgwn, the first king attested by a contemporary (Gildas); Cunedda '
               'and his sons are traditional.',
               '圭内斯王国自传统始祖库内达（约450年）起；马尔贡为首位见于同时代人（吉尔达斯）记载之王。' if STARTS in ('tradition', 'documented') else
               '圭内斯王国自首位见于同时代人（吉尔达斯）记载之马尔贡起；库内达及其诸子属传统。'),
    'P00217': ('Kingdom of Kent from Hengest (traditional, c. 455; scholars disagree whether he existed); Æthelberht I (c. 589–616) is the '
               'earliest reliably attested king.' if STARTS in ('tradition', 'documented') else 'Kingdom of Kent from Æthelberht I, the earliest reliably '
               'attested king; Hengest, Horsa and Oisc are traditional.',
               '肯特王国自传统始祖亨吉斯特（约455年；其存在与否学界有分歧）起；埃塞尔贝特一世（约589—616年）为最早可靠可考之王。' if STARTS in ('tradition', 'documented')
               else '肯特王国自最早可靠可考之埃塞尔贝特一世起；亨吉斯特、霍萨与奥伊斯克属传统。'),
    'P00218': ('Aegidius, magister militum of Gaul, refused to recognise Libius Severus (461) and ruled northern Gaul on his own account; '
               'his son Syagrius succeeded (464/465). Ends 486: Clovis I won at Soissons.',
               '高卢军事长官埃吉迪乌斯拒认利比乌斯·塞维鲁（461年），自主统治北高卢；其子西阿格里乌斯继之（464/465年）。486年终：克洛维一世胜于苏瓦松。'),
    'P00223': ('Kingdom of Sussex from Ælle (traditional, 477; historians are divided whether he existed); the record is blank from 491 '
               'until Æthelwealh (c. 660). West Saxon domination c. 686–715 and Mercian overlordship from 771/772 (local rulers styled '
               'duces); no South Saxon ruler is known after Ealdwulf; annexed by Wessex by 827.',
               '萨塞克斯王国自传统始祖埃尔（477年；其存在与否史家有分歧）起；491年后记载空白，至埃塞尔韦阿尔赫（约660年）。约686—715年受西撒克逊支配，771/772年起受麦西亚宗主'
               '（地方统治者称公爵）；埃阿尔德乌尔夫之后无可考之南撒克逊统治者；827年前并入威塞克斯。'),
    'P00225': ('Clovis I united the Franks (c. 481). One kingdom across the Merovingian and Carolingian houses: Pepin the Short, mayor of '
               'the palace, took the royal title (751) as an internal takeover (R2 v1.11), and Charlemagne was crowned emperor (800). Ends '
               '843: the Treaty of Verdun divided the empire among Louis the Pious\'s sons.',
               '克洛维一世统一法兰克人（约481年）。墨洛温与加洛林两朝为同一王国：宫相矮子丕平取王号（751年）属内部夺权（R2 v1.11），查理曼加冕为皇帝（800年）。'
               '843年终：凡尔登条约将帝国分予虔诚者路易诸子。'),
    'P00230': ('Dál Riata from Fergus Mór (traditional, c. 498; semi-legendary); Áedán mac Gabráin (574–608) is well attested. Under '
               'Pictish domination at times (741–c. 778, early 9th century). Ends c. 843, when Kenneth MacAlpin became king of the Picts and '
               'founded the kingdom of Alba.',
               '达尔里阿达自半传说之弗格斯·莫尔（传统年代约498年）起；艾丹·麦克加布兰（574—608年）记载翔实。曾数度受皮克特人支配（741年至约778年、9世纪初）。'
               '约843年终：肯尼思·麦卡尔宾为皮克特国王，建阿尔巴王国。'),
    'P00236': ('Kingdom of Essex from Æscwine (traditional, 527; the early names and dates are conjectural); Sæberht (604) is the first king '
               'tied to a dated event. Under Kentish, East Anglian and Mercian overlords; Sigered held it as dux from 812. Ends 825: ceded '
               'to Wessex after Ellendun.' if STARTS in ('tradition', 'documented') else 'Kingdom of Essex from Sæberht (604), the first king tied to a dated '
               'event. Under Kentish, East Anglian and Mercian overlords; Sigered held it as dux from 812. Ends 825: ceded to Wessex after Ellendun.',
               '埃塞克斯王国自传统始祖埃斯克温（527年；早期王名与年代皆属推测）起；萨伯尔赫特（604年）为首位可系于确年之王。先后受肯特、东盎格利亚、麦西亚宗主；'
               '812年起西格雷德以公爵身份领之。825年终：埃伦敦之战后让予威塞克斯。' if STARTS in ('tradition', 'documented') else
               '埃塞克斯王国自首位可系于确年之萨伯尔赫特（604年）起。先后受肯特、东盎格利亚、麦西亚宗主；812年起西格雷德以公爵身份领之。825年终：埃伦敦之战后让予威塞克斯。'),
    'P00237': ('Kingdom of Mercia from Icel (traditional, 527); Creoda (c. 584) is the earliest king named in any record.' if STARTS in
               ('tradition', 'documented') else 'Kingdom of Mercia from Creoda (c. 584), the earliest king named in any record; Icel is traditional.',
               '麦西亚王国自传统始祖伊切尔（527年）起；克雷奥达（约584年）为最早见于记载之王。' if STARTS in ('tradition', 'documented') else
               '麦西亚王国自最早见于记载之克雷奥达（约584年）起；伊切尔属传统。'),
    'P00242': ('Bernicia from Ida (547, Bede). Oswiu took Deira for good (654/655); from then the kingdom is Northumbria (one kingdom, '
               '§3.2). Ends 867: the Great Heathen Army killed Osberht and Ælla at York; Ecgberht I ruled as a client of the Norse, and '
               'Ricsige and Ecgberht II held the north beyond the Tyne.' if GROWTH == 'merge' else
               'Bernicia from Ida (547, Bede); Oswiu united it with Deira (654/655).',
               '伯尼西亚自伊达（547年，比德）起。奥斯维乌永久据有德伊勒（654/655年），此后称诺森布里亚（同一王国，§3.2）。867年终：异教徒大军于约克杀奥斯伯特与埃拉；'
               '埃格伯特一世为北欧人之附庸王，里克西格与埃格伯特二世据泰恩河以北。' if GROWTH == 'merge' else '伯尼西亚自伊达（547年，比德）起；奥斯维乌合并德伊勒（654/655年）。'),
    'P00247': ('Mide, the kingdom of the Southern Uí Néill (Clann Cholmáin) at Uisnech; the list of kings here begins with Domnall Midi '
               '(743), the earlier kings of Uisnech are not yet recorded. Ends 1172: Henry II granted Meath to Hugh de Lacy and Tigernán Ua '
               'Ruairc was killed.',
               '米斯为南方乌伊·尼尔（科尔曼家族）以乌斯内赫为中心之王国；此处王表始于多姆纳尔·米迪（743年），更早之乌斯内赫诸王尚未录入。1172年终：亨利二世以米斯封休·德莱西，'
               '提格尔南·乌阿·鲁艾尔克被杀。'),
    'P00259': ('Kingdom of East Anglia from Wuffa (traditional, 571; the name may be back-formed from the dynasty\'s); Rædwald (d. c. 624) '
               'is named by Bede.' + (' Ends 869: the Danes killed Edmund; the kings known from coins under Danish rule (Oswald, Æthelred) '
               'are not counted (I2).' if VIKING == 'split' else '') if STARTS in ('tradition', 'documented') else
               'Kingdom of East Anglia from Rædwald, named by Bede; Wuffa and Tytila are traditional.' +
               (' Ends 869: the Danes killed Edmund.' if VIKING == 'split' else ''),
               '东盎格利亚王国自传统始祖吴法（571年；其名或由王朝名逆推）起；雷德瓦尔德（约卒于624年）见于比德记载。' + ('869年终：丹麦人杀埃德蒙；丹麦统治下仅见于钱币之诸王'
               '（奥斯瓦尔德、埃塞尔雷德）不计（I2）。' if VIKING == 'split' else '') if STARTS in ('tradition', 'documented') else
               '东盎格利亚王国自见于比德记载之雷德瓦尔德起；吴法与提蒂拉属传统。' + ('869年终：丹麦人杀埃德蒙。' if VIKING == 'split' else '')),
    'P00278': ('Aldgisl (c. 650–c. 680) is the first Frisian king attested in historical sources. Pepin of Herstal took southern Frisia '
               '(689/690); Redbad regained it (714–719). Ends 734: Charles Martel won at the Boarn and Poppo was killed.',
               '阿尔德吉斯尔（约650年至约680年）为首位见于史籍之弗里西亚国王。赫斯塔尔的丕平取南弗里西亚（689/690年）；拉德博德收复（714—719年）。734年终：查理·马特胜于博恩河，波波战死。'),
    'P00337': ('Lothair I\'s share of the Treaty of Verdun, with the imperial title. Ends 855: divided among his sons (Italy, Lotharingia, '
               'Provence).', '洛泰尔一世依凡尔登条约所得，兼帝号。855年终：分予诸子（意大利、洛塔林吉亚、普罗旺斯）。'),
    'P00341': ('Kenneth MacAlpin, king of Dál Riata, became king of the Picts (c. 843); the Gaelic name Alba appears c. 900. The Guardians '
               'governed in John Balliol\'s name after his deposition (1296) until they submitted (1304).',
               '达尔里阿达国王肯尼思·麦卡尔宾成为皮克特国王（约843年）；盖尔语国名阿尔巴约900年出现。约翰·巴利奥尔被废（1296年）后，护国者以其名义统治，至1304年降英。'),
    'P00343': ('Godred Crovan conquered Mann (1079) and founded the Crovan dynasty of the Kingdom of Mann and the Isles; earlier kings of '
               'the Isles (Uí Ímair, 10th–11th centuries) are speculative before c. 950 (Stage 7). Norwegian overlordship; the lands of '
               'Somerled were divided off (1156/1164). Ends 1265: Magnus Olafsson died; the Treaty of Perth (1266) gave the Isles to Scotland.'
               if ISLES else 'Kingdom of the Isles (Norse-Gaelic); rulers speculative before c. 950. Ends 1265: Treaty of Perth (1266).',
               '戈德雷德·克罗万征服马恩岛（1079年），建马恩与群岛王国之克罗万王朝；更早之群岛诸王（伊瓦尔家族，10—11世纪）约950年前多属推测（第7阶段）。'
               '受挪威宗主；萨默莱德领地分出（1156/1164年）。1265年终：马格努斯·奥拉夫松卒，珀斯条约（1266年）将群岛划归苏格兰。' if ISLES else
               '群岛王国（北欧—盖尔）；约950年前诸王多属推测。1265年终：珀斯条约（1266年）。'),
    'P00347': ('Norse kingdom of Dublin from Amlaíb (853).', '都柏林北欧王国自阿姆拉伊布（853年）起。', (' Ends 1052: Diarmait mac Máel na mBó, king of Leinster, took Dublin and made '
               'his son king; afterwards the kings were installed by the over-kings of Leinster and Munster (I5 V1), and the Norse kingdom '
               'ended with the Anglo-Norman capture of 1170.' if DUBLIN == 'end1052' else ' Ends 1170: Anglo-Norman capture.').strip(),
               ('1052年终：伦斯特国王迪亚尔马特·马伊尔纳博取都柏林，立其子为王；此后诸王由伦斯特与芒斯特霸主所立（I5 V1），'
               '北欧王国于1170年盎格鲁-诺曼人攻占时终结。' if DUBLIN == 'end1052' else '1170年终：盎格鲁-诺曼人攻占。')),
    'P00348': ('Lothair II\'s kingdom from the division of Middle Francia (855).' + (' Ends 869: at his death the kingdom was partitioned '
               'between East and West Francia (Meerssen, 870). Zwentibold (895–900) was made king by his father Arnulf; the later dukes of '
               'Lotharingia were royal appointees.' if LOTHARINGIA == 'end869' else ''),
               '洛泰尔二世自中法兰克分裂（855年）所得之王国。' + ('869年终：其卒后王国为东西法兰克瓜分（墨尔森条约，870年）。兹文提博尔德（895—900年）由其父阿努尔夫立为国王；'
               '其后洛塔林吉亚诸公爵由国王任命。' if LOTHARINGIA == 'end869' else '')),
    'P00356': ('Harald Fairhair\'s kingdom (traditionally from Hafrsfjord, c. 872). Danish overlordship and the jarls of Lade (970–995, '
               '1000–1015) and Cnut\'s rule (1028–1035) are phases (I5; Cnut was accepted by the thing). Ends 1397: the Kalmar Union.',
               '金发王哈拉尔之王国（传统以哈夫斯峡湾之战为始，约872年）。丹麦宗主权与拉德伯爵统治（970—995年、1000—1015年）及克努特统治（1028—1035年）均为阶段'
               '（I5；克努特经庭会承认）。1397年终：卡尔马联合。'),
    'P00184': ('The Huns north of the Black Sea and in Pannonia (c. 370); Balamber is known only from Jordanes, Uldin (c. 400) is the first '
               'contemporary ruler, a single Hunnic kingship is clear from Rugila and Octar. Ends 469: Dengizich killed.',
               '黑海以北及潘诺尼亚之匈人（约370年）；巴拉姆贝尔仅见于约尔达内斯，乌尔丁（约400年）为首位同时代可考之统治者，自鲁吉拉与奥克塔尔起始有统一之匈人王权。469年终：邓吉兹克被杀。'),
    'P00256': ('Bayan I led the Avars into Pannonia (567). Ends 796: Pepin of Italy took the Ring and the khagan submitted; later khagans '
               '(Theodore, Abraham, Isaac) were Frankish clients (I5 V1). Nominally continued until 822 (last mention).' if AVARS == 796 else
               'Bayan I led the Avars into Pannonia (567). Ends 822 (last mention).',
               '拜扬一世率阿瓦尔人入潘诺尼亚（567年）。796年终：意大利的丕平攻破“圆环”，可汗归降；其后诸可汗（特奥多尔、亚伯拉罕、伊萨克）为法兰克附庸（I5 V1）。'
               '名义延续至822年（最后见载）。' if AVARS == 796 else '拜扬一世率阿瓦尔人入潘诺尼亚（567年）。822年终（最后见载）。'),
    'P00272': ('Samo, a Frankish merchant, was chosen king by the Wends (Fredegar: Chlothar II\'s 40th year, 623/624) and reigned 35 '
               'years; he defeated Dagobert I at Wogastisburg (631). The realm did not outlast him (658).' if SAMO == 623 else
               'Samo\'s realm, from his victory at Wogastisburg (631) to his death (658).',
               '法兰克商人萨莫为文德人推为国王（弗雷德加：克洛泰尔二世第40年，623/624年），在位35年；631年于沃加斯提斯堡败达戈贝尔特一世。其国未能延续至其身后（658年）。'
               if SAMO == 623 else '萨莫之国，自沃加斯提斯堡之胜（631年）至其卒（658年）。'),
    'P00285': ('The Alpine Slav principality after Samo (c. 658). Tributary to Bavaria from c. 745 and a Frankish vassal from 788, with its '
               'own princes (I5). Ends 828: after Ljudevit Posavski\'s revolt the princes were deposed and replaced by Frankish counts.',
               '萨莫之后之阿尔卑斯斯拉夫公国（约658年）。约745年起向巴伐利亚纳贡，788年起为法兰克附庸，仍由本土诸侯统治（I5）。828年终：柳德维特起义后诸侯被废，代以法兰克伯爵。'),
    'P00335': ('Mojmír I united Moravia (c. 833) and took Nitra; Svatopluk I made it a great power and took the royal title. Ends c. 907: '
               'the Magyars destroyed it after Pressburg.',
               '莫伊米尔一世统一摩拉维亚（约833年）并取尼特拉；斯瓦托普卢克一世使之成为强国并称王。约907年终：普雷斯堡之战后为马扎尔人所灭。'),
}
if TITLES == 'merge':
    NOTE['P00355'] = ('Bořivoj I, first historical Přemyslid duke (c. 870; under Great Moravian overlordship until 895). Royal title for '
                      'Vratislaus II (1085) and Vladislaus II (1158), hereditary from Ottokar I (1198, Golden Bull of Sicily 1212): one '
                      'polity (v1.7). Bolesław I of Poland held Prague 1003–1004 (under a year without a Přemyslid ruler).',
                      '博日沃伊一世为首位可考之普热米斯尔公爵（约870年；895年前受大摩拉维亚宗主）。弗拉季斯拉夫二世（1085年）与弗拉迪斯拉夫二世（1158年）获王号，'
                      '奥托卡一世起世袭（1198年，1212年西西里金玺诏书）：同一政权（v1.7）。波兰波列斯瓦夫一世1003—1004年据布拉格（普热米斯尔王室缺位不足一年）。')
    NOTE['P00367'] = ('The Magyar conquest of the Carpathian Basin under Árpád (c. 895). Stephen I was crowned king (1000/1001): one polity '
                      'across the change of title (v1.7).',
                      '阿尔帕德率马扎尔人征服喀尔巴阡盆地（约895年）。伊什特万一世加冕为王（1000/1001年）：称号变更前后为同一政权（v1.7）。')
    NOTE['P00338'] = ('Louis the German\'s share of the Treaty of Verdun (843), the Kingdom of the East Franks (Germany). Otto I, king since '
                      '936, was crowned emperor in Rome (962): one polity across the change of title (v1.7).',
                      '日耳曼人路易依凡尔登条约（843年）所得之东法兰克（德意志）王国。936年即位之奥托一世于962年在罗马加冕为皇帝：称号变更前后为同一政权（v1.7）。')
else:
    NOTE['P00355'] = ('Bořivoj I, first historical Přemyslid duke (c. 870). Ends 1198: Ottokar I received the hereditary royal title.',
                      '博日沃伊一世为首位可考之普热米斯尔公爵（约870年）。1198年终：奥托卡一世获世袭王号。')
    NOTE['P00367'] = ('The Magyar conquest under Árpád (c. 895). Ends 1000: Stephen I crowned king.', '阿尔帕德率马扎尔人征服（约895年）。1000年终：伊什特万一世加冕为王。')
    NOTE['P00338'] = ('Louis the German\'s share of the Treaty of Verdun (843). Ends 962: Otto I crowned emperor.', '日耳曼人路易依凡尔登条约（843年）所得。962年终：奥托一世加冕为皇帝。')
if GROWTH == 'merge':
    NOTE['P00339'] = ('Charles the Bald\'s share of the Treaty of Verdun (843), the Kingdom of the West Franks. Its magnates elected Odo '
                      '(888), Robert I (922) and Hugh Capet (987): one kingdom across the change of house (§3.2); "King of France" '
                      'from Philip II.',
                      '秃头查理依凡尔登条约（843年）所得之西法兰克王国。其权贵先后选立厄德（888年）、罗贝尔一世（922年）与于格·卡佩（987年）：王朝更替前后为同一王国（§3.2）；'
                      '腓力二世起称“法兰西国王”。')
    NOTE['P00235'] = (('Kingdom of Wessex from Cerdic (traditional, 519; dates disputed).' if STARTS in ('tradition', 'documented') else
                       'Kingdom of Wessex from Ceawlin (c. 560), named by Bede; Cerdic and Cynric are traditional.') +
                      ' Alfred and Edward the Elder were kings of the Anglo-Saxons; Æthelstan took York (927) and the title King of the '
                      'English: one kingdom (§3.2, v1.7).',
                      ('威塞克斯王国自传统始祖彻迪克（519年；年代有争议）起。' if STARTS in ('tradition', 'documented') else '威塞克斯王国自比德所载之凯武林（约560年）起；彻迪克与辛里克属传统。') +
                      '阿尔弗雷德与长者爱德华为“盎格鲁-撒克逊人之王”；埃塞尔斯坦取约克（927年）并称“英格兰人之王”：同一王国（§3.2、v1.7）。')
else:
    NOTE['P00339'] = ('Charles the Bald\'s share of the Treaty of Verdun (843). Ends 987: Hugh Capet elected.', '秃头查理依凡尔登条约（843年）所得。987年终：于格·卡佩当选。')
    NOTE['P00235'] = ('Kingdom of Wessex from Cerdic (traditional, 519). Ends 927: Æthelstan King of the English.', '威塞克斯王国自传统始祖彻迪克（519年）起。927年终：埃塞尔斯坦称英格兰人之王。')
    NOTE['P00284'] = ('Oswiu united Bernicia and Deira (654).' + (' Ends 867: the Great Heathen Army took York.' if VIKING == 'split' else ''),
                      '奥斯维乌合并伯尼西亚与德伊勒（654年）。' + ('867年终：异教徒大军攻占约克。' if VIKING == 'split' else ''))
if TITLES == 'merge':
    NOTE['P00215'] = (NOTE['P00215'][0] + ' Hywel Dda, Maredudd ab Owain, Llywelyn ap Seisyll and Gruffydd ap Llywelyn held it as kings of '
                      'Deheubarth or all Wales. Llywelyn ab Iorwerth received the homage of the Welsh princes (Aberdyfi, 1216) and Llywelyn ap '
                      'Gruffudd was recognised as Prince of Wales (Treaty of Montgomery, 1267): one polity (v1.7). Ends 1283: Edward I\'s '
                      'conquest; Dafydd ap Gruffudd captured and executed.',
                      NOTE['P00215'][1] + '海威尔·达、马雷杜德·阿布·欧文、卢埃林·阿普·塞西尔与格鲁菲德·阿普·卢埃林曾以德赫巴思或全威尔士之王领之。利韦林·阿布·约尔韦思受威尔士诸侯臣服'
                      '（1216年阿伯迪菲），利韦林·阿普·格鲁菲斯获认威尔士亲王（1267年蒙哥马利条约）：同一政权（v1.7）。1283年终：爱德华一世征服，达菲兹·阿普·格鲁菲斯被擒处死。')
if VIKING == 'split':
    NOTE[NEW['york']] = ('The Scandinavian kingdom of York (Jórvík), between the Tees and the Humber, from Halfdan\'s settlement (876). '
                         'Ends 954: Eric Bloodaxe expelled and killed; Eadred made Oswulf earl of all Northumbria.',
                         '提斯河与亨伯河之间之斯堪的纳维亚约克王国（约维克），自哈夫丹定居（876年）起。954年终：血斧埃里克被逐遇害，伊德雷德任奥斯伍尔夫为全诺森布里亚伯爵。')
    NOTE[NEW['danish_ea']] = ('Guthrum\'s Danish army settled East Anglia (880) and shared out the land; the kingdom probably included Essex. '
                              'Ends 917: the Danes of East Anglia submitted to Edward the Elder.',
                              '古斯鲁姆之丹麦军定居东盎格利亚（880年）并分配土地；王国或包括埃塞克斯。917年终：东盎格利亚丹麦人臣服长者爱德华。')
if EAST_ANGLIA == 'strict':
    NOTE[EA] = (NOTE[EA][0].split(' Ends 869')[0] + ' Ends c. 799: Mercian direct rule (gap 794–796 inside).',
                NOTE[EA][1].split('869年终')[0] + '约799年终：麦西亚直接统治（其间794—796年中断）。')
    NOTE[NEW['restored_ea']] = ('Æthelstan\'s rebellion restored independence (825) after Mercian rule; his descent from the earlier kings is '
                                'unknown (S28), so the restored kingdom is a new polity. Ends 869: the Danes killed Edmund.',
                                '埃塞尔斯坦起兵于麦西亚统治后恢复独立（825年）；其与前代诸王之世系不明（S28），故复国之王国为新政权。869年终：丹麦人杀埃德蒙。')


def split_end(pid, marker_en, marker_zh):
    """Move the closing ('Ends …') part of a note to the last span (polities with gaps)."""
    if pid not in NOTE or len(NOTE[pid]) == 4:
        return
    en, zh = NOTE[pid]
    i, j = en.find(marker_en), zh.find(marker_zh)
    if i < 0 or j < 0:
        raise SystemExit(f'{pid}: end marker not found')
    NOTE[pid] = (en[:i].strip(), zh[:j], en[i:].strip(), zh[j:])


if STARTS == 'documented':
    TS = 'Traditional (nominal) start: '
    NOTE['P00236'] = ('Kingdom of Essex from Sæberht (c. 604), the first king tied to a dated event (Bede). ' + TS + '527, Æscwine, and '
                      'his son Sledd (husband of Æthelberht\'s sister Ricula), known only from the East Saxon genealogy (I4 case note S49). '
                      'Under Kentish, East Anglian and Mercian overlords; Sigered held it as dux from 812. Ends 825: ceded to Wessex after Ellendun.',
                      '埃塞克斯王国自首位可系于确年之萨伯尔赫特（约604年，比德）起。传统（名义）起始：527年，埃斯克温及其子斯莱德（娶埃塞尔贝特之妹里库拉），'
                      '仅见于东撒克逊王室谱系（I4案例S49）。先后受肯特、东盎格利亚、麦西亚宗主；812年起西格雷德以公爵身份领之。825年终：埃伦敦之战后让予威塞克斯。')
    NOTE['P00237'] = ('Kingdom of Mercia from Cearl, the first king named by Bede (early 7th century; the kingdom existed by the end of the '
                      '6th). ' + TS + '527, Icel; Icel, Cnebba, Cynewald, Creoda and Pybba are known from the royal genealogy, and Creoda\'s '
                      'dates are later conjecture (I4 case note S49).',
                      '麦西亚王国自比德所载首位国王凯尔（7世纪初；王国于6世纪末已存在）起。传统（名义）起始：527年，伊切尔；伊切尔、克内巴、辛内瓦尔德、克雷奥达与皮巴'
                      '见于王室谱系，克雷奥达之年代为后世推测（I4案例S49）。')
    NOTE['P00259'] = ('Kingdom of East Anglia from Rædwald (c. 599), the first king known to have ruled (Bede). ' + TS + '571, Wuffa; '
                      'Wuffa and Tytil are named by Bede only as Rædwald\'s ancestors, and their dates are 13th-century guesses (I4 case note S49).'
                      + (' Ends 869: the Danes killed Edmund; the kings known from coins under Danish rule (Oswald, Æthelred) are not counted (I2).'
                         if VIKING == 'split' else ''),
                      '东盎格利亚王国自首位确知在位之雷德瓦尔德（约599年，比德）起。传统（名义）起始：571年，吴法；比德仅以吴法与提蒂尔为雷德瓦尔德之先祖，其年代为13世纪之推测'
                      '（I4案例S49）。' + ('869年终：丹麦人杀埃德蒙；丹麦统治下仅见于钱币之诸王（奥斯瓦尔德、埃塞尔雷德）不计（I2）。' if VIKING == 'split' else ''))
    NOTE['P00209'] = ('Powys from Cynan Garwyn (fl. c. 600, praised in a poem attributed to Taliesin); his son Selyf fell at Chester (613). '
                      + TS + 'c. 430, the house of Gwrtheyrn (Vortigern); Cadeyern, Cadell Ddyrnllwg (whose rise is a miracle story) and their '
                      'successors are semi-legendary, known from genealogies and the Pillar of Eliseg (I4 case note S49). From 855 Powys was held '
                      'by Rhodri Mawr, heir of Cyngen through his mother, and by kings of his line and of Deheubarth; Bleddyn ap Cynfyn founded the '
                      'Mathrafal line (1063). Ends 1160: Madog ap Maredudd\'s death; divided into Powys Fadog and Powys Wenwynwyn.',
                      '波伊斯自基南·加尔文（约600年，见于托名塔列辛之颂诗）起；其子塞利夫战死于切斯特（613年）。传统（名义）起始：约430年，古尔希尔恩（沃蒂根）家族；'
                      '卡代尔恩、卡德尔·迪尔恩鲁格（其即位为神迹故事）及其后继者属半传说，见于谱系与埃利塞格石柱（I4案例S49）。855年起由经母系继承基恩根之罗德里大王及其后裔与'
                      '德赫巴思诸王领有；布莱迪恩·阿普·基恩芬开创马斯拉法尔王系（1063年）。1160年终：马多格·阿普·马雷杜德卒，分为北波伊斯与南波伊斯。')
    NOTE['P00214'] = ('Gwent from Tewdrig (late 6th century) and his son Meurig, kings in the Book of Llandaff and its charters. ' + TS +
                      'c. 450, Ynyr Gwent; Ynyr and Caradog Freichfras are semi-legendary (records from the 11th century) and Erb is known from '
                      'pedigrees (I4 case note S49). Often joined with Glywysing as Morgannwg. Gruffydd ap Llywelyn held it 1055–1063. Normans '
                      'overran lowland Gwent from c. 1070; end date approximate.',
                      '格温特自泰乌德里格（6世纪末）及其子默里格起，二人见于《兰达夫书》及其特许状。传统（名义）起始：约450年，伊尼尔·格温特；伊尼尔与卡拉多格·弗莱赫弗拉斯'
                      '属半传说（记载始于11世纪），埃尔布仅见于谱系（I4案例S49）。常与格利维辛合为莫根努格。1055—1063年属格鲁菲德·阿普·卢埃林。约1070年起诺曼人占领格温特低地；终年为约数。')
    if EAST_ANGLIA == 'strict':
        NOTE['P00259'] = (NOTE['P00259'][0].split(' Ends 869')[0] + ' Ends c. 799: Mercian direct rule (gap 794–796 inside).',
                          NOTE['P00259'][1].split('869年终')[0] + '约799年终：麦西亚直接统治（其间794—796年中断）。')
if TITLES != 'merge':
    NOTE['P00215'] = (NOTE['P00215'][0] + ' Ends 1282: Llywelyn ap Gruffudd killed at Cilmeri (the Principality of Wales, 1216–1283, is kept '
                      'separate).', NOTE['P00215'][1] + '1282年终：利韦林·阿普·格鲁菲斯战死于基尔梅里（威尔士亲王国1216—1283年另列）。')
NOTE['P00237'] = NOTE['P00237'] + ('Ends 918: Æthelflæd\'s daughter Ælfwynn was deposed by Edward the Elder.', '918年终：埃塞尔弗拉德之女埃尔夫温为长者爱德华所废。')
NOTE['P00341'] = NOTE['P00341'] + ('Ends 1707: the Acts of Union created the Kingdom of Great Britain.', '1707年终：联合法令成立大不列颠王国。')
split_end('P00215', 'Ends 128', '128')
split_end('P00343', 'Ends 1265', '1265年终')
if VIKING == 'split' or EAST_ANGLIA != 'keep':
    if VIKING == 'split' and EAST_ANGLIA != 'strict':
        split_end('P00259', 'Ends 869', '869年终')
    elif EAST_ANGLIA == 'strict':
        split_end('P00259', 'Ends c. 799', '约799年终')
    else:
        NOTE['P00259'] = NOTE['P00259'] + ('Ends 918: absorbed into England after the Danish submission (917).', '918年终：丹麦人臣服（917年）后并入英格兰。')
if VIKING == 'split':
    split_end(NEW['york'], 'Ends 954', '954年终')
if LOTHARINGIA == 'gap':
    NOTE['P00348'] = NOTE['P00348'] + ('Ends 900: Zwentibold killed; afterwards royal dukes (I5 V1).', '900年终：兹文提博尔德被杀；此后为国王任命之公爵（I5 V1）。')

if NOTES:
    for pid in [p for p in B1 + list(NEW.values()) if p in live]:
        sp = d.spans(pid)
        base = NOTE.get(pid, ('', ''))
        s_en, s_zh = base[0], base[1]
        e_en, e_zh = (base[2], base[3]) if len(base) == 4 else ('', '')
        for s in sp:
            n = int(s['span_no'])
            if n == 1:
                en, zh = s_en, s_zh
            else:
                a = d.spans(pid)[n - 2]['end']
                c = GAPS.get((pid, int(s['start'])))
                if not c:
                    raise SystemExit(f'{pid}: no gap note for span {n} ({s["start"]})')
                en = f'After a gap ({a}–{s["start"]}: {c[0]}), {c[2]}'
                zh = f'经中断（{a}—{s["start"]}年：{c[1]}）后，{c[3]}'
            if n == len(sp) and e_en:
                en, zh = (en + ' ' + e_en).strip(), zh + e_zh
            kw = {'certainty': ''} if (n > 1 or pid in NEW.values()) and s['certainty'] else {}
            if en:
                span(pid, n, note_en=en, note_zh=zh, **kw)
            elif s['source'] != W or kw:
                span(pid, n, **kw)

    def nm(pid, t, en, zh, a='', b='', **kw):
        if pid in live:
            d.add_name(pid, t, en, zh, start=a, end=b, source=W, **kw)
    nm('P00225', 'alternative', 'Kingdom of the Franks', '法兰克王国')
    nm('P00225', 'historiographic', 'Carolingian Empire', '加洛林帝国', 800, 843)
    nm('P00341', 'historiographic', 'Kingdom of Alba', '阿尔巴王国', 843, 1286, note_en='The Gaelic name, from c. 900',
       note_zh='盖尔语国名，约900年起')
    nm('P00205', 'historiographic', 'Alt Clut', '阿尔特克鲁特', 450, 870)
    nm('P00205', 'historiographic', 'Kingdom of Cumbria', '坎布里亚王国', 870, STRATHCLYDE_END)
    nm('P00218', 'alternative', 'Domain of Soissons', '苏瓦松领地')
    nm('P00218', 'official', 'Kingdom of the Romans', '罗马人王国', note_en='Regnum Romanorum (Gregory of Tours)', note_zh='Regnum Romanorum（图尔的格雷戈里）')
    nm('P00206', 'alternative', 'Kingdom of the Burgundians', '勃艮第人王国')
    nm('P00272', 'alternative', 'Samo\'s Realm', '萨莫之国')
    nm('P00348', 'alternative', 'Kingdom of Lotharingia', '洛塔林吉亚王国')
    if ISLES:
        nm('P00343', 'alternative', 'Kingdom of Mann and the Isles', '马恩与群岛王国')
    if TITLES == 'merge':
        nm('P00355', 'official', 'Duchy of Bohemia', '波希米亚公国', 870, 1198)
        nm('P00367', 'official', 'Grand Principality of Hungary', '匈牙利大公国', 895, 1000)
        nm('P00338', 'historiographic', 'East Francia', '东法兰克王国', 843, 962)
        nm('P00338', 'alternative', 'Kingdom of Germany', '德意志王国')
        nm('P00215', 'historiographic', 'Kingdom of Gwynedd', '圭内斯王国', d.spans('P00215')[0]['start'], 1216)
    if GROWTH == 'merge':
        nm('P00339', 'historiographic', 'West Francia', '西法兰克王国', 843, 987)
        nm('P00339', 'official', 'Kingdom of the West Franks', '西法兰克王国', 843, 987, note_en='Regnum Francorum occidentalium',
           note_zh='Regnum Francorum occidentalium')
        nm('P00235', 'historiographic', 'Kingdom of Wessex', '威塞克斯王国', d.spans('P00235')[0]['start'], 927)
        nm('P00242', 'historiographic', 'Bernicia', '伯尼西亚', 547, 654)
    if VIKING == 'split':
        nm(NEW['york'], 'alternative', 'Jórvík', '约维克')
        nm(NEW['york'], 'historiographic', 'Scandinavian York', '斯堪的纳维亚约克')

    CODES = {'P00225': 'FRA;DEU;BEL;NLD;LUX;CHE;AUT', 'P00337': 'ITA;FRA;DEU;BEL;NLD;LUX;CHE', 'P00348': 'DEU;FRA;BEL;NLD;LUX',
             'P00184': 'HUN;AUT;SVK;ROU;SRB;UKR', 'P00256': 'HUN;AUT;SVK;SRB;HRV;ROU', 'P00272': 'CZE;SVK;AUT', 'P00285': 'AUT;SVN',
             'P00335': 'CZE;SVK', 'P00278': 'NLD;DEU', 'P00206': 'FRA;CHE', 'P00343': 'GBR;IMN'}
    for pid, c in CODES.items():
        if pid in live:
            d.set_polity(pid, present_day_codes=c, source=W)
    if TITLES == 'merge':
        d.set_polity('P00338', present_day_codes='DEU;AUT;CHE;NLD;BEL;LUX;CZE;ITA;FRA;POL;SVN', source=W)

# ---- attribute ranges clipped to spans --------------------------------------------------------------------------------------------
for pid in alive() & (set(B1) | set(TOUCHED) | set(NEW.values())):
    sp = d.spans(pid)
    lo, hi = int(sp[0]['start']), sp[-1]['end']
    for a in [a for a in d.t['polity_attributes'] if a['polity_id'] == pid]:
        if hi and a['end'] and int(a['end']) > int(hi):
            d._note('set_attribute', pid, f'{a["attribute"]} {a["value_id"]}: end {a["end"]} -> {hi} (span end)', W)
            a['end'] = hi; d._touch('polity_attributes')
        if a['start'] and int(a['start']) < lo:
            d._note('set_attribute', pid, f'{a["attribute"]} {a["value_id"]}: start {a["start"]} -> {lo} (span start)', W)
            a['start'] = str(lo); d._touch('polity_attributes')
    for x, y in zip(sp, sp[1:]):           # attribute rows crossing a gap are cut in two (§3.3a)
        ge, gs = int(x['end']), int(y['start'])
        for a in [a for a in d.t['polity_attributes'] if a['polity_id'] == pid and a['start'] and a['end']]:
            if int(a['start']) <= ge and int(a['end']) >= gs:
                d.t['polity_attributes'].append({**a, 'start': str(gs), 'is_primary': 'false'})
                d._note('split_attribute', pid, f'{a["attribute"]} {a["value_id"]} {a["start"]}–{a["end"]} cut at the gap {ge}…{gs}', W)
                a['end'] = str(ge); d._touch('polity_attributes')

# ---- D12 relations --------------------------------------------------------------------------------------------------------------------
live = alive()
if RELATIONS:
    def rel(a, b, y='', en='', zh='', t='succeeded_by', end=''):
        if a in live and b in live and a != b:
            d.add_relation(a, b, t, start=y, end=end, source=W, note_en=en, note_zh=zh)
    for pid in ('P00337', 'P00339', 'P00338'):
        rel(pid, 'P00225', 843, 'Treaty of Verdun', '凡尔登条约', t='split_from')
    rel('P00348', 'P00337', 855, 'Division among Lothair I\'s sons', '洛泰尔一世诸子分国', t='split_from')
    if LOTHARINGIA != 'keep':
        ly = int(d.spans('P00348')[-1]['end']) if LOTHARINGIA == 'end869' else 869
        rel('P00348', 'P00338', ly, 'Treaty of Meerssen (870)', '墨尔森条约（870年）', t='merged_into')
        rel('P00348', 'P00339', ly, 'Treaty of Meerssen (870)', '墨尔森条约（870年）', t='merged_into')
    rel('P00218', 'P00225', 486, 'Conquered by Clovis I', '为克洛维一世征服', t='merged_into')
    rel('P00206', 'P00225', 534, 'Conquered by the Franks', '为法兰克人征服', t='merged_into')
    rel('P00278', 'P00225', 734, 'Battle of the Boarn', '博恩河之战', t='merged_into')
    rel('P00285', 'P00225', 828, 'Princes replaced by Frankish counts', '诸侯为法兰克伯爵所代', t='merged_into')
    rel('P00285', 'P00225', 788, t='vassal_of', end=828)
    rel('P00230', 'P00341', DAL_RIATA or 850, 'Kenneth MacAlpin, king of the Picts', '肯尼思·麦卡尔宾为皮克特国王')
    rel('P00205', 'P00341', STRATHCLYDE_END, 'Absorbed by Alba', '并入阿尔巴', t='merged_into')
    rel('P00343', 'P00341', 1265, 'Treaty of Perth (1266)', '珀斯条约（1266年）', t='merged_into')
    rel('P00343', 'P00356', 1103 if ISLES else 1098, t='vassal_of', end=1265)
    for pid, y in (('P00217', KENT_END if OVERLORDS else 871), ('P00223', int(d.spans('P00223')[-1]['end'])), ('P00236', 825)):
        en_, zh_ = {785: ('Offa\'s direct rule; Wessex from 825', '奥法直接统治；825年起属威塞克斯'),
                    791: ('Mercian rule; annexed by Wessex by 827', '麦西亚统治；827年前并入威塞克斯')}.get(y, ('Annexed by Wessex', '并入威塞克斯'))
        rel(pid, 'P00235', y, en_, zh_, t='merged_into')
    rel('P00237', 'P00235', 918, 'Ælfwynn deposed by Edward the Elder', '埃尔夫温为长者爱德华所废', t='merged_into')
    if VIKING == 'split':
        rel(NORTHUMBRIA, NEW['york'], '', 'Halfdan\'s settlement after the fall of York (867)', '约克陷落（867年）后哈夫丹定居')
        rel(NEW['york'], ENGLAND, 954, 'Eric Bloodaxe expelled', '血斧埃里克被逐', t='merged_into')
        last_ea = NEW.get('restored_ea', EA)
        rel(last_ea, NEW['danish_ea'], '', 'Danish conquest (869); Guthrum\'s settlement (880)', '丹麦征服（869年）；古斯鲁姆定居（880年）')
        rel(NEW['danish_ea'], 'P00235', 917, 'Submitted to Edward the Elder', '臣服长者爱德华', t='merged_into')
    else:
        rel(NORTHUMBRIA, ENGLAND, 954, t='merged_into')
        rel(EA, 'P00235', 918, t='merged_into')
    if EAST_ANGLIA == 'strict':
        d.add_relation(NEW['restored_ea'], EA, 'restoration_of', source=W,
                       note_en='Restored after Mercian rule; descent of Æthelstan unknown (S28)', note_zh='麦西亚统治后复国；埃塞尔斯坦世系不明（S28）')
    rel(WALES, 'P00487', 1283, 'Edward I\'s conquest', '爱德华一世征服', t='merged_into')
    for pid in ('P00536', 'P00537'):
        rel(pid, 'P00209', 1160, 'Division of Powys', '波伊斯分裂', t='split_from')
    for pid in ('P00510', 'P00511'):
        rel(pid, 'P00198', 1118, 'Treaty of Glanmire', '格兰迈尔条约', t='split_from')
    rel('P00356', 'P00688', 1397, 'Kalmar Union', '卡尔马联合', t='merged_into')
    rel('P00355', 'P00335', 883, t='vassal_of', end=895)

# ---- retired IDs that pointed at a polity now merged away are re-pointed ----------------------------------------------------
gone = {r['id']: r['replaced_by'] for r in d.t['retired_ids'] if r['session'] == 'S49'}
for r in d.t['retired_ids']:
    while r['replaced_by'] in gone and gone[r['replaced_by']]:
        d._note('set_retired', r['id'], f'replaced_by {r["replaced_by"]} -> {gone[r["replaced_by"]]} (that polity was merged)', W)
        r['replaced_by'] = gone[r['replaced_by']]; d._touch('retired_ids')

d.save()
