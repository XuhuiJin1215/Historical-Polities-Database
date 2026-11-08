"""S50 — Stage 2.11, regional pass G08 West, North and Central Europe, batch B2: polities starting 900–1499 (16 left after S49),
plus the later parts of the polities merged in S49 (England, the Holy Roman Empire, France, Bohemia, Hungary).

Wales (Deheubarth, Powys Fadog and Wenwynwyn), Ireland (Thomond, Desmond), England after 1016 and 1066, the Kingdom of Arles,
Iceland, medieval Denmark and Sweden and the Kalmar Union, Poland, the Teutonic Order, Saxony, Austria, and the Habsburg period
of Bohemia and Hungary. Spans checked against English Wikipedia.
Rules: standards v1.15 personal unions (§3.2), proposed amendment v1.17 (the Kalmar Union is a personal union, not a formal union),
v1.7 (title changes), R2 (external conquest), §3.3/§3.3a (gaps and restorations), I5 (vassals), the S49 conventions.
Decisions are switches below (see notes/sessions/2026-11-06-S50-G08-B2.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S50_G08_B2.py   then  python scripts/validate.py
"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S50) -----------------------------------------------------------------------------------------
NOTES = True                  # D1: source and note on every B2 span; names; codes; small ruler fixes (HRE Otto III, Austria
                              #     Ladislaus, Poland's missing reigns)
KALMAR = 'union_1523'         # D2 (standards v1.17): the Kalmar Union is a personal union (Wikipedia: "Status: personal union");
                              #     'union_1523' = Denmark, Norway and Sweden continue through 1397–1523 as separate kingdoms, the
                              #     Kalmar polity is retired into Denmark and recorded as a union; and, by the same rule, Sweden
                              #     1523– is merged into medieval Sweden (Gustav Vasa elected, §3.2), Denmark–Norway 1523–1814 into
                              #     Denmark (Frederick I elected within the Oldenburg house), Norway ends 1537 (made a Danish province);
                              #     'union' = only 1397–1523 changes (the 1523 polities stay for B3); 'keep' = status quo
ENGLAND_1016 = 'split'        # D3: Cnut's conquest (R2): 'split' = Anglo-Danish kingdom 1016–1042 is a new polity; England (Wessex)
                              #     has a gap and continues with Edward the Confessor (§3.3: same house, 25 years without the polity);
                              #     'strict' = Edward's kingdom 1042–1066 is a further new polity (restoration_of);
                              #     'keep' = 1016–1042 a phase (status quo; inconsistent with 1066)
INTERREGNUM = True            # D4: Commonwealth of England 1649–1660 added (a republic: R1); gaps in England 1649–1660 and Scotland
                              #     1651–1660; Charles II's restoration continues both (§3.3); Union of the Crowns cut around the gap
HUNGARY_END = 1849            # D5 (v1.15): 1849 = the Habsburg kingdom continues as a separate realm until neo-absolutism suspended
                              #     its constitution; 1867 = to the Compromise (legal-continuity view); 1526 = status quo (Mohács)
BOHEMIA_END = 1749            # D6 (v1.15): 1749 = until the Bohemian Court Chancellery was dissolved ("Crown of Bohemia de facto
                              #     dissolved", Wikipedia); 1627 = Renewed Land Ordinance; 1620 = status quo (White Mountain)
POLAND = 'merge'              # D7: 'merge' = Civitas Schinesghe + Kingdom of Poland one polity (v1.7, as Bohemia and Hungary),
                              #     starting c. 960 with Mieszko I (first attested); 'separate' = status quo
POLAND_GAP = False            # D7b: True = gap 1037–1039 (pagan reaction, Bretislaus I's invasion; Casimir I returned 1039)
WALES = 'gaps'                # D8: 'gaps' = Deheubarth gap 1093–1116 (Norman conquest); Powys Wenwynwyn gaps 1208–1210, 1216–1241,
                              #     1257–1263, 1274–1277 (annexed by the princes of Gwynedd while its house was in exile); rival Welsh
                              #     dynasts who took a kingdom's own throne stay phases (Deheubarth 1023–1063, as Powys in S49);
                              #     'keep' = no gaps
IRISH = 'surrender'           # D9: 'surrender' = Gaelic kingdoms end at the surrender of the kingship (Thomond 1543 as now):
                              #     Desmond 1565 (Earl of Clancare), Leinster 1550 (Cathaoir mac Airt renounced the title; revisits
                              #     S49 D9c); 'keep' = Desmond 1596, Leinster 1603
ARLES_START = 888             # D10a: 888 = Upper Burgundy under the same Welf house (§3.2 growth, as Wessex–England); 933 = keep
TEUTONIC_START = 1230         # D10b: 1230 = Treaty of Kruszwica, conquest from the Chełmno Land; 1226 = keep (Golden Bull of Rimini)
UNIONS = True                 # D11: personal unions met in B2
RELATIONS = True              # D12

d = Data('.', session='S50')
W = 'enwiki'
DIS = 'disputed'

ENG_W, ENG, FRA, HRE, BOH, HUN = 'P00235', 'P00487', 'P00339', 'P00338', 'P00355', 'P00367'
DEH, ARL, THO, DES, FAD, WEN = 'P00394', 'P00404', 'P00510', 'P00511', 'P00536', 'P00537'
ICE, DEN, SWE, KAL, CIV, POL = 'P00401', 'P00409', 'P00432', 'P00688', 'P00430', 'P00464'
TEU, SAX, AUT, NOR, SCO, LEI = 'P00575', 'P00659', 'P00726', 'P00356', 'P00341', 'P00199'
DKN, SWE2, AEMP, PRU, PLC, AH = 'P00778', 'P00779', 'P00921', 'P00780', 'P00804', 'P01028'
B2 = [DEH, ENG_W, ARL, FRA, ENG, THO, DES, FAD, WEN, ICE, DEN, SWE, KAL, HRE, CIV, HUN, POL, BOH, TEU, SAX, AUT]
TOUCHED = [NOR, SCO, LEI, DKN, SWE2]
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
    a, b = rid(pid, name, first_start), rid(pid, name, second_start)
    end = next(r['end'] for r in d.t['rulers'] if r['ruler_id'] == b)
    d.set_ruler(a, end=end, source=W, reason=why)
    d.delete_ruler(b, source=W, reason='same tenure as ' + a + ' (merged polities)')


def merge_into(keep, absorb, en, zh, why='one polity (v1.7 / §3.2)'):
    d.merge(keep, absorb, source=W, reason_en=en, reason_zh=zh)
    d.join_spans(keep, source=W, reason=why)


def king(pid, en, zh, a, b, title='title.king', role='monarch', why='', note_en='', note_zh='', **kw):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=a, end=b, source=W,
                       reason=why or 'reign added (span extended or reign missing)', note_en=note_en, note_zh=note_zh, **kw)


def split_row(pid, name, start, last, resume, why):
    """A ruler whose tenure is cut by a gap: the row ends at `last`, a copy resumes at `resume`."""
    r0 = next(r for r in d.t['rulers'] if r['ruler_id'] == rid(pid, name, start))
    end = r0['end']
    d.set_ruler(r0['ruler_id'], end=last, source=W, reason=why)
    king(pid, r0['name_en'], r0['name_zh'], resume, end, title=r0['title_id'], role=r0['role'], why=why,
         note_en=r0['note_en'], note_zh=r0['note_zh'])


def add_phase_at(pid, at, en, zh, why):
    """Cut the phase covering year `at` so that a new phase starts in `at` (grades copied; Stage 3 re-rates)."""
    for p in d.phases(pid):
        ps, pe = int(p['start']), d._end(p['end'])
        if ps < at <= pe:
            q = dict(p)
            q.update({'phase_id': d.next_phase_id(pid), 'start': str(at), 'name_en': en, 'name_zh': zh, 'note_en': '',
                      'note_zh': '', 'legacy_score': ''})
            d.t['phases'].append(q)
            for n in ('ratings', 'measures'):
                for r in [r for r in d.t[n] if r['scope_id'] == p['phase_id']]:
                    d.t[n].append({**r, 'scope_id': q['phase_id']}); d._touch(n)
            d._note('split_phase', f'{p["phase_id"]};{q["phase_id"]}', f'{d.label(pid)}: new phase {en} from {at} '
                    f'(grades copied). {why}', W)
            p['end'] = str(at - 1)
            d._touch('phases')
            return q['phase_id']
    raise SystemExit(f'{pid}: no phase covers {at}')


def phase_named(pid, start, en, zh):
    for p in d.phases(pid):
        if p['start'] == str(start):
            d.set_phase(p['phase_id'], name_en=en, name_zh=zh, source=W, reason='phase renamed after a boundary change')
            return
    raise SystemExit(f'{pid}: no phase starting {start}')


def del_relation(frm, to, rtype, why):
    for r in list(d.t['relations']):
        if (r['from_id'], r['to_id'], r['type']) == (frm, to, rtype):
            d.t['relations'].remove(r); d._touch('relations')
            d._note('delete_row', f'{frm}->{to}', f'relations: {json.dumps(r, ensure_ascii=False)}. {why}', W)


def cut_union_member(uid, pid, last, resume, why):
    """A union membership crossing a gap of the member is cut around it (V21)."""
    for r in list(d.t['union_members']):
        if r['union_id'] == uid and r['polity_id'] == pid and int(r['start']) <= last and resume <= d._end(r['end']):
            d.t['union_members'].append({**r, 'start': str(resume)})
            d._note('set_union_member', f'{uid};{pid}', f'{r["start"]}–{r["end"]} cut to {r["start"]}–{last} and '
                    f'{resume}–{r["end"] or "present"}. {why}', W)
            r['end'] = str(last)
            d._touch('union_members')
            return
    raise SystemExit(f'no membership {uid} {pid} across {last}–{resume}')


def rating_copy(src):
    r = next(x for x in d.t['ratings'] if x['scope_id'] == src)
    return {k: r[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}


# ---- D1 small fixes and vocabulary -----------------------------------------------------------------------------------
if True:   # vocabulary used by D4 and D5
    d.add_term('titles', id='title.lord_protector', en='Lord Protector', zh='护国公', gender='n', source=W,
               note_en='Head of state of the Commonwealth of England, Scotland and Ireland (1653–1659)',
               note_zh='英格兰、苏格兰和爱尔兰共和国国家元首（1653—1659年）')
    d.add_term('titles', id='title.governor_president', en='Governor-President', zh='执政总督', gender='n', source=W,
               note_en='Kormányzó-elnök of the Hungarian State (April–August 1849)', note_zh='匈牙利国（1849年4—8月）之执政总督')
if NOTES:
    # HRE: Otto III was king from 983, emperor from 996
    king(HRE, 'Otto III', '奥托三世', 983, 996, why='king of the East Franks from 983 (crowned at Aachen, aged three); emperor 996')
    # Austria: Ladislaus the Posthumous was the first formal archduke (1453–1457); Frederick V ruled from 1457
    king(AUT, 'Ladislaus the Posthumous', '遗腹子拉迪斯劳斯', 1453, 1457, title='title.archduke',
         why='Duke of Austria 1440–1457 (Frederick III regent until 1452); first archduke in the Wikipedia list',
         note_en='Also king of Bohemia and Hungary', note_zh='兼波希米亚与匈牙利国王')
    d.set_ruler(rid(AUT, 'Frederick V', 1453), start=1457, source=W,
                reason='ruled Austria in his own right after Ladislaus\'s death (1457), with Albert VI in Vienna 1462–1463',
                note_en='Emperor Frederick III; shared Austria with his brother Albert VI until 1463',
                note_zh='即皇帝腓特烈三世；1463年前与其弟阿尔布雷希特六世分治奥地利')
    # Arles from Upper Burgundy (888)
    if ARLES_START == 888:
        span(ARL, start=888)
        d.set_ruler(rid(ARL, 'Rudolf II', 933), start=912, source=W, reason='king of Upper Burgundy from 912; of united Burgundy 933')
        king(ARL, 'Rudolf I', '鲁道夫一世', 888, 912, why='elected king of Upper Burgundy at Saint-Maurice (888)')
        d.set_polity(ARL, founder_en='Rudolf I', founder_zh='鲁道夫一世', source=W)
    # Teutonic Order from 1230
    if TEUTONIC_START == 1230:
        span(TEU, start=1230)
        d.set_ruler(rid(TEU, 'Hermann von Salza', 1226), start=1230, source=W,
                    reason='grand master 1210–1239; the state in Prussia from 1230', note_en='Grand master from 1210',
                    note_zh='1210年起任大团长')
    # Poland's missing reigns (ruler gaps of the review sheet)
    d.set_ruler(rid(POL, 'Bolesław III Wrymouth', 1107), start=1102, source=W,
                reason='ruled with his half-brother Zbigniew 1102–1107, alone from 1107',
                note_en='With Zbigniew 1102–1107', note_zh='1102—1107年与兹比格涅夫共治')
    king(POL, 'Bolesław II the Generous', '博莱斯瓦夫二世', 1058, 1076, title='title.duke_gongjue',
         why='duke of Poland from 1058; crowned king 1076')
    king(POL, 'Władysław I the Short', '瓦迪斯瓦夫一世', 1306, 1320, title='title.high_duke',
         why='duke of Kraków (high duke) from 1306; crowned king 1320')
    for pid in (DEN, ICE):
        span(pid, start_precision='circa' if pid == DEN else '')

# ---- D2 Kalmar Union (personal union, standards v1.17) ---------------------------------------------------------------------
if KALMAR in ('union', 'union_1523'):
    del_relation(NOR, KAL, 'merged_into', 'the Kalmar Union was a personal union, not a polity (standards v1.17)')
    merge_into(DEN, KAL, 'the Kalmar Union was a personal union in which Denmark, Norway and Sweden kept their own councils and law '
               '(standards v1.17); its kings were the kings of Denmark, so the Kalmar entry is Denmark\'s span 1397–1523 and the '
               'union is recorded in unions.csv', '卡尔马联合为共主邦联，丹麦、挪威、瑞典各保其议会与法律（标准v1.17）；其国王即丹麦国王，'
               '故卡尔马条目即丹麦1397—1523年之区间，联合另录于unions.csv', why='Denmark across the Kalmar Union (v1.15/v1.17)')
    join_rows(DEN, 'Margaret I', 1387, 1397, 'one reign over Denmark (1387–1412)')
    d.set_ruler(rid(DEN, 'Eric of Pomerania', 1397), start=1396, source=W, reason='elected king of Denmark 1396; deposed 1439',
                note_en='Crowned at Kalmar (1397); Margaret governed until her death (1412)',
                note_zh='1397年于卡尔马加冕；玛格丽特执政至其去世（1412年）')
    # Norway
    n_end = 1537 if KALMAR == 'union_1523' else 1523
    span(NOR, end=n_end)
    add_phase_at(NOR, 1398, 'Kalmar Union and Danish Ascendancy', '卡尔马联合与丹麦主导', 'Norway continues in the Kalmar Union')
    d.set_ruler(rid(NOR, 'Margaret I', 1388), end=1412, source=W, reason='governed Norway until her death (1412)')
    for en, zh, a, b, note_en, note_zh in (
            ('Eric of Pomerania', '波美拉尼亚的埃里克', 1389, 1442, 'Proclaimed king 1389; deposed 1442', '1389年立为国王；1442年被废'),
            ('Christopher of Bavaria', '巴伐利亚的克里斯托弗', 1442, 1448, '', ''),
            ('Charles I', '卡尔一世', 1449, 1450, 'Karl Knutsson Bonde, king of Sweden (Charles VIII); ousted by Christian I',
             '即瑞典国王卡尔八世（卡尔·克努特松·邦德）；为克里斯蒂安一世所逐'),
            ('Christian I', '克里斯蒂安一世', 1450, 1481, '', ''),
            ('John', '约翰', 1483, 1513, 'Hans; interregnum 1481–1483', '即汉斯；1481—1483年王位虚悬'),
            ('Christian II', '克里斯蒂安二世', 1513, 1523, '', '')):
        king(NOR, en, zh, a, b, note_en=note_en, note_zh=note_zh, why='king of Norway in the Kalmar Union')
    if KALMAR == 'union_1523':
        king(NOR, 'Frederick I', '弗雷德里克一世', 1524, 1533, why='accepted as king by the Norwegian council (1524)')
        king(NOR, 'Olav Engelbrektsson', '奥拉夫·恩格尔布雷克松', 1533, 1537, role='regent', title='title.regent_shezheng',
             why='archbishop of Nidaros; led the Norwegian council of the realm in the interregnum after Frederick I\'s death',
             note_en='Archbishop of Nidaros; fled in 1537', note_zh='尼达罗斯大主教；1537年出逃')
    # Sweden
    span(SWE, end=1523)
    add_phase_at(SWE, 1398, 'Kalmar Union and the Sture Regents', '卡尔马联合与斯图雷摄政', 'Sweden continues in the Kalmar Union')
    d.set_ruler(rid(SWE, 'Margaret I', 1389), end=1412, source=W, reason='governed Sweden until her death (1412)')
    R = 'title.regent_shezheng'
    for en, zh, a, b, role, title, note_en, note_zh in (
            ('Eric of Pomerania', '波美拉尼亚的埃里克', 1396, 1439, 'monarch', 'title.king', 'Eric XIII; deposed by the council (1439)',
             '即埃里克十三世；为参政院所废（1439年）'),
            ('Engelbrekt Engelbrektsson', '恩格尔布雷克特·恩格尔布雷克松', 1435, 1436, 'regent', R, 'Captain of the realm (rikshövitsman) '
             'after the rising of 1434', '1434年起义后任王国统帅'),
            ('Karl Knutsson Bonde', '卡尔·克努特松·邦德', 1438, 1440, 'regent', R, 'Regent of Sweden', '瑞典摄政'),
            ('Christopher of Bavaria', '巴伐利亚的克里斯托弗', 1441, 1448, 'monarch', 'title.king', '', ''),
            ('Charles VIII', '卡尔八世', 1448, 1457, 'monarch', 'title.king', 'Karl Knutsson Bonde; elected by the Swedes', '即卡尔·克努特松·邦德；瑞典人推选'),
            ('Christian I', '克里斯蒂安一世', 1457, 1464, 'monarch', 'title.king', '', ''),
            ('Charles VIII', '卡尔八世', 1464, 1465, 'monarch', 'title.king', 'Second reign', '第二次在位'),
            ('Charles VIII', '卡尔八世', 1467, 1470, 'monarch', 'title.king', 'Third reign', '第三次在位'),
            ('Sten Sture the Elder', '老斯滕·斯图雷', 1470, 1497, 'regent', R, 'Regent of Sweden', '瑞典摄政'),
            ('John', '约翰', 1497, 1501, 'monarch', 'title.king', 'Hans, king of Denmark and Norway', '即汉斯，丹麦与挪威国王'),
            ('Sten Sture the Elder', '老斯滕·斯图雷', 1501, 1503, 'regent', R, 'Second regency', '第二次摄政'),
            ('Svante Nilsson', '斯万特·尼尔松', 1504, 1512, 'regent', R, 'Regent of Sweden', '瑞典摄政'),
            ('Sten Sture the Younger', '小斯滕·斯图雷', 1512, 1520, 'regent', R, 'Regent of Sweden; fell at Bogesund', '瑞典摄政；战死于博格松德'),
            ('Christian II', '克里斯蒂安二世', 1520, 1521, 'monarch', 'title.king', 'Crowned in Stockholm (Stockholm Bloodbath, 1520)',
             '于斯德哥尔摩加冕（斯德哥尔摩惨案，1520年）'),
            ('Gustav Vasa', '古斯塔夫·瓦萨', 1521, 1523, 'regent', R, 'Regent during the Swedish War of Liberation', '瑞典解放战争期间任摄政')):
        king(SWE, en, zh, a, b, role=role, title=title, note_en=note_en, note_zh=note_zh,
             why='king or regent of Sweden 1397–1523 (A.3: effective regents)')
    if KALMAR == 'union_1523':
        merge_into(SWE, SWE2, 'Gustav Vasa, regent from 1521, was elected king by the Riksdag at Strängnäs (1523): the Swedish kingdom '
                   'continued under a native house (§3.2; R2 internal)', '1521年起任摄政之古斯塔夫·瓦萨于斯特兰奈斯国会当选国王（1523年）：'
                   '瑞典王国在本国王室下延续（§3.2；R2内部）', why='one Swedish kingdom across the election of 1523 (§3.2)')
        d.set_polity(SWE, name_en='Kingdom of Sweden', name_zh='瑞典王国', qualifier_en='', qualifier_zh='', source=W)
        d.set_ruler(rid(SWE, 'Gustav I', 1523), source=W, reason='= Gustav Vasa, regent 1521–1523',
                    note_en='Gustav Vasa; regent from 1521', note_zh='即古斯塔夫·瓦萨；1521年起任摄政')
        merge_into(DEN, DKN, 'Frederick I was elected by the Danish council after Christian II\'s deposition (1523), within the Oldenburg '
                   'house; Norway was made a Danish province (1536–1537): one Danish kingdom (§3.2)',
                   '克里斯蒂安二世被废后弗雷德里克一世由丹麦参政院推选（1523年），属奥尔登堡王室；挪威降为丹麦行省（1536—1537年）：同一丹麦王国（§3.2）',
                   why='one Danish kingdom across 1523 (§3.2)')
        d.set_polity(DEN, qualifier_en='to 1814', qualifier_zh='1814年前', present_day_codes='DNK;NOR;ISL;SWE;DEU', source=W)
        add_phase_at(DEN, 1537, 'Denmark–Norway', '丹麦—挪威', 'Norway a Danish province from 1537')
        phase_named(DEN, 1524, 'Oldenburg Kingdom and Reformation', '奥尔登堡王国与宗教改革')

# ---- D3 England 1016–1042 ------------------------------------------------------------------------------------------------
if ENGLAND_1016 in ('split', 'strict'):
    d.add_gap(ENG_W, last_year=1016, resume_year=1042, source=W,
              reason_en='Cnut of Denmark conquered England after Edmund Ironside\'s death (R2); the House of Wessex returned with Edward the Confessor')
    phase_named(ENG_W, 1042, 'Restored House of Wessex', '威塞克斯王室复辟')
    for a_ in [a_ for a_ in d.t['polity_attributes'] if a_['polity_id'] == ENG_W and a_['start'] and int(a_['start']) <= 1016
               and a_['end'] and int(a_['end']) >= 1042]:
        d.t['polity_attributes'].append({**a_, 'start': '1042'})
        d._note('set_attribute', ENG_W, f'{a_["attribute"]} {a_["value_id"]} {a_["start"]}–{a_["end"]} cut at the gap 1016–1042', W)
        a_['end'] = '1016'
        d._touch('polity_attributes')
    rc = rating_copy(ENG_W)
    ad = d.add_polity(fields={'name_en': 'Kingdom of England', 'name_zh': '英格兰王国', 'qualifier_en': 'Anglo-Danish',
                              'qualifier_zh': '丹麦王朝', 'region_id': 'reg.west_europe', 'present_day_codes': 'GBR',
                              'founder_en': 'Cnut the Great', 'founder_zh': '克努特大帝', 'evidence_tier': 'A'},
                      spans=[{'start': 1016, 'end': 1042, 'source': W}],
                      phases=[{'name_en': 'Cnut\'s Kingdom and the North Sea Empire', 'name_zh': '克努特王国与北海帝国', 'start': 1016, 'end': 1035},
                              {'name_en': 'Harold Harefoot and Harthacnut', 'name_zh': '飞毛腿哈罗德与哈撒克努特', 'start': 1036, 'end': 1042}],
                      ratings={**rc, 'method': 'manual', 'note_en': 'Copied from P00235; re-rate in Stage 3', 'note_zh': '暂录自P00235；第三阶段重评'},
                      source=W, reason_en='external conquest by the Danish house of Cnut (R2), as 1066')
    NEW['anglo_danish'] = ad
    d.move_rulers([rid(ENG_W, 'Cnut', 1016), rid(ENG_W, 'Harold Harefoot', 1035), rid(ENG_W, 'Harthacanute', 1040)], ad,
                  source=W, reason='kings of the Anglo-Danish kingdom (1016–1042)')
    if ENGLAND_1016 == 'strict':
        ed = d.split(ENG_W, 1042, new={'name_en': 'Kingdom of England', 'name_zh': '英格兰王国', 'qualifier_en': 'Restored Wessex',
                                       'qualifier_zh': '威塞克斯王朝复辟', 'founder_en': 'Edward the Confessor', 'founder_zh': '忏悔者爱德华'},
                     link='', reason_en='Edward the Confessor\'s kingdom after 25 years of Danish rule: the strict reading of §3.3 (5)',
                     reason_zh='丹麦统治25年后之忏悔者爱德华王国：§3.3第5条之严格解读', source=W)
        NEW['edward'] = ed
        for att in ('ethnic_group', 'capital', 'language', 'religion', 'government_type'):
            rows = [a_ for a_ in d.t['polity_attributes'] if a_['polity_id'] == ed and a_['attribute'] == att]
            if rows and not any(a_['is_primary'] == 'true' for a_ in rows):
                rows[0]['is_primary'] = 'true'; d._touch('polity_attributes')
        d.add_relation(ed, ENG_W, 'restoration_of', source=W)

# ---- D4 Commonwealth of England (1649–1660) ---------------------------------------------------------------------------
if INTERREGNUM:
    d.add_gap(ENG, last_year=1649, resume_year=1660, source=W,
              reason_en='the monarchy was abolished; Commonwealth and Protectorate until the Restoration')
    phase_named(ENG, 1660, 'Restoration and Glorious Revolution', '复辟与光荣革命')
    split_row(SCO, 'Charles II', 1649, 1651, 1660, 'Scotland was conquered after Worcester (1651) and united with the Commonwealth')
    d.add_gap(SCO, last_year=1651, resume_year=1660, source=W,
              reason_en='Cromwellian conquest (Dunbar 1650, Worcester 1651) and union with the Commonwealth')
    phase_named(SCO, 1660, 'Restoration Kingdom', '复辟王国')
    cut_union_member('U0008', ENG, 1649, 1660, 'England had no king 1650–1659')
    cut_union_member('U0008', SCO, 1651, 1660, 'Scotland was part of the Commonwealth 1652–1659')
    rc = rating_copy(ENG)
    cw = d.add_polity(fields={'name_en': 'Commonwealth of England', 'name_zh': '英格兰共和国', 'region_id': 'reg.west_europe',
                              'present_day_codes': 'GBR;IRL', 'founder_en': 'Oliver Cromwell', 'founder_zh': '奥利弗·克伦威尔',
                              'evidence_tier': 'A'},
                      spans=[{'start': 1649, 'end': 1660, 'source': W}],
                      phases=[{'name_en': 'Commonwealth under the Rump Parliament', 'name_zh': '残缺议会治下之共和国', 'start': 1649, 'end': 1653},
                              {'name_en': 'Protectorate and Restored Commonwealth', 'name_zh': '护国公体制与恢复之共和国', 'start': 1654, 'end': 1660}],
                      ratings={**rc, 'method': 'manual', 'note_en': 'Copied from P00487; re-rate in Stage 3', 'note_zh': '暂录自P00487；第三阶段重评'},
                      source=W, reason_en='a republic filling the gap in the English monarchy (R1; §3.3: the regime that fills a gap is its own polity)')
    NEW['commonwealth'] = cw
    LP = 'title.lord_protector'
    king(cw, 'Oliver Cromwell', '奥利弗·克伦威尔', 1653, 1658, role='head_of_state', title=LP,
         why='Lord Protector under the Instrument of Government', note_en='Lord General from 1650; the Council of State governed 1649–1653',
         note_zh='1650年起任军队总司令；1649—1653年由国务会议执政')
    king(cw, 'Richard Cromwell', '理查德·克伦威尔', 1658, 1659, role='head_of_state', title=LP,
         why='Lord Protector until the army recalled the Rump (May 1659)')

# ---- D5 Hungary after 1526 (v1.15) -------------------------------------------------------------------------------------------
if HUNGARY_END != 1526:
    span(HUN, end=HUNGARY_END)
    add_phase_at(HUN, 1527, 'Royal Hungary and the Ottoman Wars', '王室匈牙利与奥斯曼战争', 'the Habsburg kingdom continues (v1.15)')
    add_phase_at(HUN, 1700, 'Habsburg Kingdom of Hungary', '哈布斯堡治下之匈牙利王国', 'after the reconquest (Karlowitz, 1699)')
    for en, zh, a, b in (('Ferdinand I', '斐迪南一世', 1526, 1564), ('Maximilian', '马克西米利安', 1564, 1576), ('Rudolf', '鲁道夫', 1576, 1608),
                         ('Matthias II', '马提亚斯二世', 1608, 1619), ('Ferdinand II', '斐迪南二世', 1619, 1637),
                         ('Ferdinand III', '斐迪南三世', 1637, 1657), ('Leopold I', '利奥波德一世', 1657, 1705), ('Joseph I', '约瑟夫一世', 1705, 1711),
                         ('Charles III', '查理三世', 1711, 1740), ('Joseph II', '约瑟夫二世', 1780, 1790), ('Leopold II', '利奥波德二世', 1790, 1792),
                         ('Francis I', '弗朗茨一世', 1792, 1835), ('Ferdinand V', '斐迪南五世', 1835, 1848)):
        king(HUN, en, zh, a, b, why='Habsburg king of Hungary (elected 1526; hereditary from 1687)')
    king(HUN, 'Maria Theresa', '玛丽亚·特蕾西娅', 1740, 1780, title='title.queen', why='queen regnant of Hungary (Pragmatic Sanction)')
    king(HUN, 'Francis Joseph I', '弗朗茨·约瑟夫一世', 1848, HUNGARY_END, why='emperor of Austria from December 1848',
         note_en='The diet refused to recognise him (December 1848); crowned king only in 1867',
         note_zh='议会拒绝承认（1848年12月）；1867年方加冕为王')
    king(HUN, 'Lajos Kossuth', '科苏特·拉约什', 1849, 1849, role='head_of_state', title='title.governor_president',
         why='Governor-President after the Declaration of Independence (14 April – 11 August 1849)')
    king(HUN, 'John Zápolya', '扎波利亚·亚诺什', 1526, 1540, role='rival_claimant', why='crowned king by the diet in 1526; held the east (Eastern Hungarian Kingdom)',
         note_en='John I; rival of Ferdinand I; his eastern kingdom became the Principality of Transylvania (1570)',
         note_zh='即亚诺什一世，斐迪南一世之对立君主；其东部王国后为特兰西瓦尼亚公国（1570年）')
    king(HUN, 'John Sigismund Zápolya', '扎波利亚·亚诺什·西吉斯蒙德', 1540, 1570, role='rival_claimant',
         why='elected king as an infant (1540); renounced the royal title at Speyer (1570)')

# ---- D6 Bohemia after 1620 (v1.15) -------------------------------------------------------------------------------------------
if BOHEMIA_END != 1620:
    span(BOH, end=BOHEMIA_END)
    add_phase_at(BOH, 1527, 'Habsburg Kingdom of the Estates', '哈布斯堡治下之等级王国', 'Habsburg kings elected by the estates')
    add_phase_at(BOH, 1621, 'Kingdom after White Mountain', '白山战役后之王国', 'after the defeat of the estates (1620)')
    d.set_ruler(rid(BOH, 'Ferdinand II', 1619), end=1637 if BOHEMIA_END > 1637 else BOHEMIA_END, source=W,
                reason='king 1619–1637 (deposed by the rebel estates 1619–1620)', note_en='Elected king 1617; deposed by the estates 1619, restored 1620',
                note_zh='1617年当选国王；1619年为等级会议所废，1620年复位')
    d.set_ruler(rid(BOH, 'Frederick I', 1619), role='rival_claimant', source=W, reason='elected by the rebel estates; fled after White Mountain',
                note_en='Frederick V of the Palatinate, the "Winter King"', note_zh='即普法尔茨的腓特烈五世，“冬王”')
    if BOHEMIA_END == 1749:
        for en, zh, a, b in (('Ferdinand III', '斐迪南三世', 1637, 1657), ('Leopold I', '利奥波德一世', 1657, 1705),
                             ('Joseph I', '约瑟夫一世', 1705, 1711), ('Charles II', '查理二世', 1711, 1740)):
            king(BOH, en, zh, a, b, why='Habsburg king of Bohemia (hereditary from 1627)')
        king(BOH, 'Maria Theresa', '玛丽亚·特蕾西娅', 1740, 1749, title='title.queen', why='queen regnant of Bohemia until the reforms of 1749')
        king(BOH, 'Charles Albert', '查理·阿尔布雷希特', 1741, 1743, role='rival_claimant',
             why='elector of Bavaria, crowned king of Bohemia in Prague (1741) during the War of the Austrian Succession',
             note_en='Charles III of Bohemia, later Emperor Charles VII', note_zh='即波希米亚的查理三世，后为皇帝查理七世')

# ---- D7 Poland -------------------------------------------------------------------------------------------------------------------
if POLAND == 'merge':
    drop(POL, 'Bolesław I the Brave', 1025, 'same reign as Civitas Schinesghe\'s row (one polity, v1.7)')
    merge_into(CIV, POL, 'Bolesław I was crowned king (1025): a change of title by the Piast duchy (v1.7, as Bohemia and Hungary in S49)',
               '波列斯瓦夫一世加冕为王（1025年）：皮亚斯特公国之称号变更（v1.7，同S49之波希米亚与匈牙利）')
    d.set_polity(CIV, name_en='Kingdom of Poland', name_zh='波兰王国', present_day_codes='POL;UKR', source=W)
    span(CIV, start=960, start_precision='circa')
    d.set_ruler(rid(CIV, 'Mieszko I', 966), start=960, start_precision='circa', source=W,
                reason='first historical Piast ruler, attested from 963 (Widukind); reign from c. 960')
POLAND_ID = CIV if POLAND == 'merge' else POL
if POLAND_GAP:
    king(POLAND_ID, 'Casimir I the Restorer', '卡西米尔一世', 1034, 1037, title='title.high_duke', why='heir after Mieszko II; expelled 1037')
    d.add_gap(POLAND_ID, last_year=1037, resume_year=1039, source=W,
              reason_en='pagan reaction and Bretislaus I\'s invasion; Casimir I returned in 1039')

# ---- D8 Wales ------------------------------------------------------------------------------------------------------------------------
if WALES == 'gaps':
    d.add_gap(DEH, last_year=1093, resume_year=1116, source=W, reason_en='Norman conquest after Rhys ap Tewdwr fell at Brecon (1093)')
    phase_named(DEH, 1116, 'Revival under Gruffydd ap Rhys and the Lord Rhys', '格鲁菲德·阿普·里斯与里斯勋爵之复兴')
    split_row(WEN, 'Gwenwynwyn ab Owain', 1195, 1208, 1210, 'held by King John at Shrewsbury (1208); restored 1210')
    d.set_ruler(rid(WEN, 'Gruffudd ap Gwenwynwyn', 1216), start=1241, end=1257, source=W, reason='in exile 1216–1241; restored by Henry III',
                note_en='Driven into exile 1257–1263 and 1274–1277', note_zh='1257—1263年、1274—1277年流亡')
    king(WEN, 'Gruffudd ap Gwenwynwyn', '格鲁菲斯·阿普·格温温温', 1263, 1274, title='title.prince', why='submitted to Llywelyn ap Gruffudd and restored (1263)')
    king(WEN, 'Gruffudd ap Gwenwynwyn', '格鲁菲斯·阿普·格温温温', 1277, 1283, title='title.prince', why='restored by Edward I (1277)',
         note_en='Lord of Powis (marcher lordship) after 1283; d. 1286', note_zh='1283年后为波伊斯边区领主；卒于1286年')
    for a, b, why in ((1208, 1210, 'King John held Gwenwynwyn; Llywelyn ab Iorwerth seized Southern Powys'),
                      (1216, 1241, 'Llywelyn ab Iorwerth drove out Gwenwynwyn and ruled Southern Powys'),
                      (1257, 1263, 'Llywelyn ap Gruffudd drove Gruffudd into exile'),
                      (1274, 1277, 'Llywelyn ap Gruffudd seized it after Gruffudd\'s plot')):
        d.add_gap(WEN, last_year=a, resume_year=b, source=W, reason_en=why)
    for y_, en_, zh_ in ((1210, 'Gwenwynwyn\'s Restoration', '格温温温复位'), (1241, 'Gruffudd ap Gwenwynwyn under Henry III', '亨利三世治下之格鲁菲斯'),
                         (1263, 'Under Llywelyn ap Gruffudd', '卢埃林·阿普·格鲁菲斯宗主下'), (1277, 'Restoration by Edward I and End', '爱德华一世复立与终结')):
        phase_named(WEN, y_, en_, zh_)

# ---- D9 Ireland -----------------------------------------------------------------------------------------------------------------------
if IRISH == 'surrender':
    span(DES, end=1565, drop_phases=True)
    prune(DES, 'surrender and regrant: Domhnall MacCarthy Mór created Earl of Clancare (24 June 1565)')
    king(LEI, 'Cathaoir mac Airt Mac Murchadha Caomhánach', '卡希尔·麦克阿尔特·麦克穆尔哈达·卡姆哈纳赫', 1547, 1550,
         why='The Mac Murchada; publicly renounced the title in Dublin (4 November 1550)',
         note_en='Baron Ballyanne for life (1554)', note_zh='1554年受封终身巴利安男爵')
    span(LEI, end=1550, drop_phases=True)
    prune(LEI, 'after the renunciation of the kingship (1550); later kings were chosen in rebellion (nominal)')

# ---- D11 personal unions (v1.15) ------------------------------------------------------------------------------------------------
if UNIONS:
    eng_cnut = NEW.get('anglo_danish', ENG_W)
    d.add_union('North Sea Empire', '北海帝国', [(eng_cnut, 1019, 1035), (DEN, 1019, 1035), (NOR, 1028, 1035)], source=W,
                note_en='Cnut the Great, king of England from 1016, inherited Denmark (1018/1019) and was accepted as king of Norway (1028); '
                        'the realms parted at his death (1035).',
                note_zh='1016年起为英格兰国王之克努特大帝继承丹麦（1018/1019年），1028年为挪威所奉；1035年其卒后诸国分离。')
    d.add_union('England and Denmark (Harthacnut)', '英格兰—丹麦联合（哈撒克努特）', [(eng_cnut, 1040, 1042), (DEN, 1040, 1042)],
                source=W, note_en='Harthacnut, king of Denmark from 1035, succeeded his half-brother Harold Harefoot in England (1040).',
                note_zh='1035年起为丹麦国王之哈撒克努特于1040年继其异母兄飞毛腿哈罗德为英格兰国王。')
    pol = POLAND_ID
    d.add_union('Bohemia and Poland (Přemyslid)', '波希米亚—波兰联合（普热米斯尔）', [(BOH, 1300, 1306), (pol, 1300, 1306)], source=W,
                note_en='Wenceslaus II of Bohemia was crowned king of Poland at Gniezno (1300); his son Wenceslaus III (also king of Hungary '
                        '1301–1305 before his father\'s death) held both crowns until he was murdered (1306).',
                note_zh='波希米亚之瓦茨拉夫二世于格涅兹诺加冕为波兰国王（1300年）；其子瓦茨拉夫三世（其父在世时曾为匈牙利国王，1301—1305年）兼领两国至1306年遇刺。')
    d.add_union('Hungary and Poland (Louis I)', '匈牙利—波兰联合（路易一世）', [(HUN, 1370, 1382), (pol, 1370, 1382)], source=W,
                note_en='Louis I of Hungary succeeded his uncle Casimir III in Poland (1370) under earlier agreements; at his death the realms '
                        'passed to his daughters Mary (Hungary) and Jadwiga (Poland).',
                note_zh='匈牙利路易一世依前约继其舅卡西米尔三世为波兰国王（1370年）；其卒后两国分归其女玛丽亚（匈牙利）与雅德维加（波兰）。')
    d.add_union('Poland and Hungary (Władysław III)', '波兰—匈牙利联合（瓦迪斯瓦夫三世）', [(pol, 1440, 1444), (HUN, 1440, 1444)], source=W,
                note_en='Władysław III of Poland was elected king of Hungary (1440) and fell at Varna (1444).',
                note_zh='波兰瓦迪斯瓦夫三世当选匈牙利国王（1440年），1444年战死于瓦尔纳。')
    d.add_union('Bohemia and Hungary (Sigismund and Albert)', '波希米亚—匈牙利联合（西吉斯蒙德与阿尔布雷希特）',
                [(BOH, 1419, 1439), (HUN, 1419, 1439)], source=W,
                note_en='Sigismund, king of Hungary from 1387, inherited Bohemia (1419; recognised there only in 1436); his son-in-law '
                        'Albert of Austria held both crowns 1437–1439.',
                note_zh='1387年起为匈牙利国王之西吉斯蒙德继承波希米亚（1419年；1436年方获当地承认）；其婿奥地利的阿尔布雷希特1437—1439年兼领两国。')
    d.add_union('Austria, Bohemia and Hungary (Ladislaus the Posthumous)', '奥地利—波希米亚—匈牙利联合（遗腹子拉迪斯劳斯）',
                [(AUT, 1453, 1457), (BOH, 1453, 1457), (HUN, 1453, 1457)], source=W,
                note_en='Albert II\'s posthumous son Ladislaus was archduke of Austria and king of Bohemia and Hungary until his death (1457).',
                note_zh='阿尔布雷希特二世之遗腹子拉迪斯劳斯为奥地利大公及波希米亚、匈牙利国王，至1457年去世。')
    hab = [(AUT, 1526, 1804)]
    if BOHEMIA_END:
        hab.append((BOH, 1526, BOHEMIA_END))
    if HUNGARY_END != 1526:
        hab.append((HUN, 1526, HUNGARY_END))
        hab.append((AEMP, 1804, HUNGARY_END))
    d.add_union('Habsburg Monarchy', '哈布斯堡君主国', hab, source=W,
                note_en='From 1526 the Habsburg archdukes of Austria were also elected kings of Bohemia and Hungary; each kingdom kept its '
                        'own diet and law (a composite monarchy). Bohemia\'s separate administration ended in 1749; from 1804 the Austrian '
                        'Empire took the place of the archduchy; Hungary\'s constitution was suspended in 1849.',
                note_zh='自1526年起，哈布斯堡家族之奥地利大公兼任经选举之波希米亚与匈牙利国王；各王国保有其议会与法律（复合君主国）。'
                        '波希米亚之独立行政于1749年终止；1804年起奥地利帝国取代大公国；匈牙利宪法于1849年中止。')
    if KALMAR in ('union', 'union_1523'):
        last = 1533 if KALMAR == 'union_1523' else 1523
        kal = [(DEN, 1397, last), (NOR, 1397, 1448), (NOR, 1450, last)]
        kal += [(SWE, a, b) for a, b in ((1397, 1439), (1441, 1448), (1457, 1464), (1497, 1501), (1520, 1521))]
        d.add_union('Kalmar Union', '卡尔马联合', kal, source=W,
                    note_en='Eric of Pomerania was crowned king of Denmark, Norway and Sweden at Kalmar (1397); the kingdoms kept their own '
                            'councils, laws and administration (a personal union). Sweden left it repeatedly under its own kings and regents '
                            'and for good under Gustav Vasa (1523); Frederick I (to 1533) was the last union king of Denmark and Norway.',
                    note_zh='波美拉尼亚的埃里克于卡尔马加冕为丹麦、挪威、瑞典三国国王（1397年）；三国各保其参政院、法律与行政（共主邦联）。'
                            '瑞典屡在本国国王与摄政下脱离，1523年于古斯塔夫·瓦萨治下永久脱离；弗雷德里克一世（至1533年）为丹麦与挪威末位联合君主。')
        d.add_union_member('U0020', SWE, 1389, 1397, 'Margaret ruled Sweden from 1389 (Åsle)', '玛格丽特自1389年（奥斯勒之战）起统治瑞典', source=W)
        d.add_union('Sweden and Norway (Charles VIII)', '瑞典—挪威联合（卡尔八世）', [(SWE, 1449, 1450), (NOR, 1449, 1450)], source=W,
                    note_en='Charles VIII of Sweden was elected king of Norway (1449) but gave it up to Christian I (1450).',
                    note_zh='瑞典卡尔八世当选挪威国王（1449年），1450年让予克里斯蒂安一世。')

# ---- D12 relations ---------------------------------------------------------------------------------------------------------------------
live = alive()
if RELATIONS:
    def rel(a, b, t, s='', e='', **kw):
        if a in live and b in live:
            d.add_relation(a, b, t, start=s, end=e, source=W, **kw)
    rel(ARL, HRE, 'merged_into', 1032, note_en='Rudolph III\'s kingdom passed to Conrad II', note_zh='鲁道夫三世之王国归康拉德二世')
    rel(ICE, NOR, 'merged_into', 1262, note_en='Old Covenant (1262–1264)', note_zh='旧约（1262—1264年）')
    rel(FAD, ENG, 'merged_into', 1277)
    rel(WEN, ENG, 'merged_into', 1283, note_en='Parliament of Shrewsbury; marcher lordship of Powis', note_zh='什鲁斯伯里议会；波伊斯边区领地')
    rel(TEU, POLAND_ID, 'vassal_of', 1466, 1525, note_en='Second Peace of Thorn', note_zh='第二次托伦和约')
    rel(TEU, PRU, 'succeeded_by', 1525, note_en='Treaty of Kraków; secularisation', note_zh='克拉科夫条约；世俗化')
    rel(POLAND_ID, PLC, 'merged_into', 1569, note_en='Union of Lublin', note_zh='卢布林联合')
    rel(SAX, 'P00932', 'succeeded_by', 1806)
    rel(AUT, AEMP, 'succeeded_by', 1804)
    if BOHEMIA_END == 1749:
        rel(BOH, AUT, 'merged_into', 1749, note_en='Bohemian and Austrian chancelleries merged (Haugwitz reforms)',
            note_zh='波希米亚与奥地利宫廷总理府合并（豪格维茨改革）')
    if HUNGARY_END == 1867:
        rel(HUN, AH, 'succeeded_by', 1867, note_en='Compromise of 1867', note_zh='1867年妥协')
    if 'anglo_danish' in NEW:
        rel(ENG_W, NEW['anglo_danish'], 'succeeded_by', 1016)
        if 'edward' in NEW:
            rel(NEW['anglo_danish'], NEW['edward'], 'succeeded_by', 1042)
    if 'commonwealth' in NEW:
        rel(ENG, NEW['commonwealth'], 'succeeded_by', 1649)
    if KALMAR == 'union_1523':
        rel(NOR, DEN, 'merged_into', 1537, note_en='Norway declared a Danish province (1536)', note_zh='挪威被宣布为丹麦行省（1536年）')
    elif KALMAR == 'union':
        rel(DEN, DKN, 'succeeded_by', 1523); rel(NOR, DKN, 'merged_into', 1523); rel(SWE, SWE2, 'succeeded_by', 1523)

# ---- D1 notes, names, codes -------------------------------------------------------------------------------------------------------
GAPS = {   # (polity, resume year): (cause en, cause zh, rest en, rest zh)
    (DEH, 1116): ('Norman conquest after Rhys ap Tewdwr fell at Brecon', '里斯·阿普·图德尔战死于布雷肯后诺曼人征服',
                  'his son Gruffydd ap Rhys recovered part of the kingdom (Cantref Mawr) in the revolt of 1116; his sons and the Lord Rhys '
                  '(1155–1197) rebuilt it (§3.3: the same house, 22 years).',
                  '其子格鲁菲德·阿普·里斯于1116年起义中收复王国一部（大坎特雷夫）；其诸子与里斯勋爵（1155—1197年）重建王国（§3.3：同一王室，相隔22年）。'),
    (ENG_W, 1042): ('Danish rule: Cnut and his sons', '丹麦统治：克努特及其子',
                    'Edward the Confessor, son of Æthelred, was chosen king; the House of Wessex returned under the same title and law after '
                    '25 years without it (§3.3).', '埃塞尔雷德之子忏悔者爱德华被推为王；威塞克斯王室在中断25年后以同一称号与法律复辟（§3.3）。'),
    (ENG, 1660): ('the Commonwealth and Protectorate', '共和国与护国公时期',
                  'Charles II, son of Charles I, was restored with the monarchy, the House of Lords and the Church of England, and his reign was '
                  'dated from 1649 (§3.3: the same house and title, the prior order reinstated, 11 years). William III and Mary II were offered '
                  'the crown by the Convention Parliament (1689, §3.2).',
                  '查理一世之子查理二世复辟，君主制、上议院与英格兰教会随之恢复，其在位追溯自1649年（§3.3：同一王室与称号，恢复原有秩序，相隔11年）。'
                  '威廉三世与玛丽二世由非常议会奉上王位（1689年，§3.2）。'),
    (SCO, 1660): ('Cromwellian conquest and union with the Commonwealth', '克伦威尔征服与并入共和国',
                  'Charles II, crowned at Scone in 1651, was restored with the Scottish Parliament and Privy Council (§3.3: 9 years).',
                  '1651年于斯昆加冕之查理二世复辟，苏格兰议会与枢密院随之恢复（§3.3：相隔9年）。'),
    (WEN, 1210): ('King John held Gwenwynwyn at Shrewsbury and Llywelyn ab Iorwerth seized Southern Powys', '约翰王于什鲁斯伯里扣押格温温温，大卢埃林占据南波伊斯',
                  'Gwenwynwyn was released and restored.', '格温温温获释复位。'),
    (WEN, 1241): ('Llywelyn ab Iorwerth of Gwynedd drove out Gwenwynwyn, who died in exile, and ruled Southern Powys', '圭内斯之大卢埃林逐格温温温（卒于流亡），自领南波伊斯',
                  'his son Gruffudd ap Gwenwynwyn was restored by Henry III when Dafydd ap Llywelyn submitted.',
                  '达菲德·阿普·卢埃林臣服时，亨利三世复立其子格鲁菲斯·阿普·格温温温。'),
    (WEN, 1263): ('Llywelyn ap Gruffudd drove Gruffudd into exile in England', '卢埃林·阿普·格鲁菲斯逐格鲁菲斯流亡英格兰',
                  'Gruffudd submitted to Llywelyn and was restored.', '格鲁菲斯臣服于卢埃林而复位。'),
    (WEN, 1277): ('Llywelyn ap Gruffudd seized it after Gruffudd\'s plot against him (1274)', '格鲁菲斯谋刺卢埃林（1274年）后其领地为卢埃林所夺',
                  'Edward I\'s war restored Gruffudd.', '爱德华一世之战争使格鲁菲斯复位。'),
    ('P00430', 1039): ('pagan reaction and Bretislaus I\'s invasion', '异教反动与布热季斯拉夫一世入侵',
                       'Casimir I the Restorer, son of Mieszko II, returned with German and Rus\' help.', '梅什科二世之子“复兴者”卡西米尔一世在德意志与罗斯援助下归国。'),
}
NOTE = {
    DEH: ('Hywel Dda joined Seisyllwg and Dyfed (c. 920). The kingship was often contested: Rhydderch ab Iestyn and his son Gruffydd ap '
          'Rhydderch of Morgannwg, and Gruffydd ap Llywelyn of Gwynedd (heir of Maredudd ab Owain through his mother), took the throne '
          '(1023–1063); rival dynasts who took the kingdom\'s own throne are phases.',
          '海威尔·达合并塞西尔威格与戴费德（约920年）。王位屡遭争夺：莫根努格之里泽尔赫·阿布·伊斯廷及其子格鲁菲德·阿普·里泽尔赫、圭内斯之格鲁菲德·阿普·卢埃林'
          '（经母系为马雷杜德·阿布·欧文之后裔）先后据王位（1023—1063年）；对立王族夺取本国王位作阶段处理。',
          'Ends 1197: the Lord Rhys died; his sons divided Deheubarth, and Llywelyn the Great partitioned it among them (Aberdyfi, 1216).',
          '1197年终：里斯勋爵卒，诸子分裂德赫巴思，1216年大卢埃林于阿伯迪菲为之分地。'),
    ARL: ('Rudolph I of the Elder House of Welf was elected king of Upper Burgundy at Saint-Maurice (888); his son Rudolph II received Lower '
          'Burgundy (Provence) from Hugh of Arles (933) in exchange for his Italian claims: one kingdom under the same house (§3.2, as '
          'Wessex–England), the Kingdom of Burgundy, called the Kingdom of Arles from the 12th century.' if ARLES_START == 888 else
          'Rudolph II of Upper Burgundy received Lower Burgundy (Provence) from Hugh of Arles (933): the Kingdom of Burgundy, called the '
          'Kingdom of Arles from the 12th century.',
          '韦尔夫老家族之鲁道夫一世于圣莫里斯当选上勃艮第国王（888年）；其子鲁道夫二世以放弃意大利王位为条件，自阿尔勒的于格处获下勃艮第（普罗旺斯）（933年）：'
          '同一王室下之同一王国（§3.2，同威塞克斯—英格兰），即勃艮第王国，12世纪起称阿尔勒王国。' if ARLES_START == 888 else
          '上勃艮第之鲁道夫二世自阿尔勒的于格处获下勃艮第（普罗旺斯）（933年）：勃艮第王国，12世纪起称阿尔勒王国。',
          'Ends 1032: Rudolph III died without heirs and the kingdom passed to Emperor Conrad II under earlier agreements. Nominally '
          'continued until 1378 as one of the three kingdoms of the Empire, without a royal government of its own.',
          '1032年终：鲁道夫三世无嗣而卒，王国依前约归皇帝康拉德二世。名义上作为帝国三王国之一延续至1378年，但已无本国王室政府。'),
    THO: ('The O\'Brien kingdom of North Munster from the Treaty of Glanmire (1118), which divided Munster with Desmond. Its kings kept '
          'their own succession, forces and wars under the English lordship (I5; Dysert O\'Dea, 1318).',
          '奥布莱恩家族之北芒斯特王国，始于格兰迈尔条约（1118年）与德斯蒙德分割芒斯特。英格兰领主权下其国王仍保有自身继承、兵力与战争（I5；1318年迪塞特奥迪之战）。',
          'Ends 1543: Murrough O\'Brien surrendered the kingship and was created Earl of Thomond (surrender and regrant).',
          '1543年终：穆罗·奥布莱恩交出王位，受封托蒙德伯爵（交出再授）。'),
    DES: ('The MacCarthy Mór kingdom of South Munster from the Treaty of Glanmire (1118). After the Anglo-Norman settlement it shrank to '
          'Kerry and west Cork but kept its own kings, forces and wars (I5).',
          '麦卡锡·莫尔家族之南芒斯特王国，始于格兰迈尔条约（1118年）。盎格鲁-诺曼人定居后退缩至凯里与科克西部，但仍保有本国国王、兵力与战争（I5）。',
          'Ends 1565: Domhnall MacCarthy Mór surrendered the kingship and was created Earl of Clancare (surrender and regrant, as Thomond '
          'in 1543). Nominally continued until his death (1596).' if IRISH == 'surrender' else
          'Ends 1596: death of Domhnall MacCarthy Mór, the last king, created Earl of Clancare in 1565.',
          '1565年终：多纳尔·麦卡锡·莫尔交出王位，受封克兰卡尔伯爵（交出再授，同1543年之托蒙德）。名义上延续至其去世（1596年）。' if IRISH == 'surrender' else
          '1596年终：末代国王多纳尔·麦卡锡·莫尔（1565年受封克兰卡尔伯爵）卒。'),
    FAD: ('Northern Powys under Gruffudd Maelor I after the division of Powys (1160); named after Madog ap Gruffudd Maelor (d. 1236).',
          '1160年波伊斯分裂后格鲁菲兹·梅洛尔一世治下之北波伊斯；以马多格·阿普·格鲁菲兹·梅洛尔（卒于1236年）得名。',
          'Ends 1277: Madog ap Gruffudd died; his young sons\' lands came under Edward I\'s wardship after the Treaty of Aberconwy and were '
          'lost in the war of 1282–1283.',
          '1277年终：马多格·阿普·格鲁菲兹卒；阿伯康威条约后其幼子之领地受爱德华一世监护，并于1282—1283年战争中丧失。'),
    WEN: ('Southern Powys under Owain Cyfeiliog after the division of Powys (1160); named after his son Gwenwynwyn.',
          '1160年波伊斯分裂后欧文·基菲利奥格治下之南波伊斯；以其子格温温温得名。',
          'Ends 1283: after the Edwardian conquest the principality was abolished at the Parliament of Shrewsbury; the de la Pole family held '
          'it as the marcher lordship of Powis.', '1283年终：爱德华征服后，什鲁斯伯里议会废除该亲王国；德拉波尔家族以波伊斯边区领地据之。'),
    ICE: ('The Althing was established (930); the lawspeaker presided, and the chieftains (goðar) held power without a king.',
          '阿尔庭成立（930年）；法律宣讲者主持之，诸酋长（戈迪）掌权而无国王。',
          'Ends 1262: by the Old Covenant (1262–1264) the Icelanders submitted to the king of Norway.', '1262年终：冰岛人依旧约（1262—1264年）臣服挪威国王。'),
    HUN: None, BOH: None, FRA: None, HRE: None, ENG_W: None, NOR: None, SCO: None, LEI: None,
    ENG: ('William of Normandy\'s conquest (1066), an external house (R2). The Angevin, Plantagenet, Lancastrian, Yorkist, Tudor and Stuart '
          'kings followed by inheritance or within the royal kin (§3.2); Wales annexed 1283; union of the crowns with Scotland from 1603.',
          '诺曼底的威廉征服（1066年），外来王室（R2）。安茹、金雀花、兰开斯特、约克、都铎与斯图亚特诸王经继承或于王族内更替（§3.2）；1283年兼并威尔士；1603年起与苏格兰共戴一君。',
          'Ends 1707: the Acts of Union created the Kingdom of Great Britain.', '1707年终：联合法令成立大不列颠王国。'),
    TEU: (('The Teutonic Order\'s state in Prussia from the Treaty of Kruszwica (1230), when the knights began the conquest from the Chełmno '
           'Land (the Golden Bull of Rimini, 1226, is its charter).' if TEUTONIC_START == 1230 else
           'The Teutonic Order\'s state in Prussia from the Golden Bull of Rimini (1226).') +
          ' After the Second Peace of Thorn (1466) the grand masters were vassals of the Polish crown but kept their election, forces and wars '
          '(I5; war of 1519–1521). The Livonian branch (to 1561) is not included.',
          ('条顿骑士团之普鲁士国家，始于克鲁什维察条约（1230年），骑士团自海乌姆诺地区开始征服（1226年里米尼金玺诏书为其特许状）。' if TEUTONIC_START == 1230 else
           '条顿骑士团之普鲁士国家，始于里米尼金玺诏书（1226年）。') +
          '第二次托伦和约（1466年）后大团长为波兰王室之封臣，但仍保有选举、兵力与战争（I5；1519—1521年战争）。利沃尼亚分支（至1561年）未计入。',
          'Ends 1525: Albert of Brandenburg-Ansbach secularised the state as the Duchy of Prussia (Treaty of Kraków).',
          '1525年终：勃兰登堡-安斯巴赫的阿尔布雷希特将其世俗化为普鲁士公国（克拉科夫条约）。'),
    SAX: ('The Ascanian duchy of Saxe-Wittenberg, whose electoral vote was fixed by the Golden Bull (1356; significance filter). When the '
          'Ascanian line died out (1422) Emperor Sigismund enfeoffed Frederick of Meissen (1423); Charles V transferred the electorate from '
          'the Ernestine to the Albertine Wettins (1547). Both are continuity of the electorate (§3.2).',
          '阿斯坎尼家族之萨克森-维滕贝格公国，其选侯票由金玺诏书确定（1356年；重要性筛选）。阿斯坎尼家系绝嗣（1422年）后皇帝西吉斯蒙德以之封授迈森的腓特烈（1423年）；'
          '查理五世将选侯位由韦廷家族埃内斯特系转予阿尔贝特系（1547年）。二者均视为选侯国之延续（§3.2）。',
          'Ends 1806: Frederick Augustus III took the title of king (Peace of Posen) as the Empire dissolved.',
          '1806年终：帝国解体之际腓特烈·奥古斯特三世取国王称号（波森和约）。'),
    AUT: ('The Habsburg duchy of Austria, raised to an archduchy when Emperor Frederick III confirmed the Privilegium Maius (1453); included from '
          'that year as the dominant house of the Empire (significance filter). From 1526 the archdukes were also kings of Bohemia and Hungary '
          '(the Habsburg Monarchy, a union of crowns, v1.15); this entry stands for the Austrian hereditary lands and the dynasty\'s central '
          'government.',
          '哈布斯堡家族之奥地利公国，皇帝腓特烈三世确认《大特许状》（1453年）后升为大公国；作为帝国之主导王室自该年计入（重要性筛选）。1526年起大公兼任波希米亚与匈牙利国王'
          '（哈布斯堡君主国，共主联合，v1.15）；本条目指奥地利世袭领地及王朝中央政府。',
          'Ends 1804: Francis II proclaimed the Austrian Empire.', '1804年终：弗朗茨二世宣告成立奥地利帝国。'),
}
if KALMAR in ('union', 'union_1523'):
    NOTE[DEN] = ('Gorm the Old\'s kingdom (c. 936). Cnut the Great ruled it with England and Norway (North Sea Empire, 1019–1035). From '
                 '1397 its kings were also kings of Norway and, at times, of Sweden in the Kalmar Union, a personal union in which each '
                 'kingdom kept its own council and law (§3.2 v1.15, standards v1.17).' + (
                     ' Frederick I was elected by the Danish council after Christian II\'s deposition (1523), within the Oldenburg house '
                     '(§3.2). Norway was declared a Danish province (1536–1537) and governed from Copenhagen (Denmark–Norway); absolute '
                     'monarchy from 1660 (a phase, v1.4).' if KALMAR == 'union_1523' else ''),
                 '老戈姆之王国（约936年）。克努特大帝兼领英格兰与挪威（北海帝国，1019—1035年）。1397年起其国王兼任挪威国王，并时而兼任瑞典国王，'
                 '即卡尔马联合，为各国保有本国参政院与法律之共主邦联（§3.2 v1.15，标准v1.17）。' + (
                     '克里斯蒂安二世被废后弗雷德里克一世由丹麦参政院推选（1523年），属奥尔登堡王室（§3.2）。挪威被宣布为丹麦行省（1536—1537年），'
                     '由哥本哈根统治（丹麦—挪威）；1660年起为绝对君主制（阶段，v1.4）。' if KALMAR == 'union_1523' else ''),
                 'Ends 1814: by the Treaty of Kiel Denmark ceded Norway to Sweden.' if KALMAR == 'union_1523' else
                 'Ends 1523: Christian II was deposed (Denmark–Norway under Frederick I).',
                 '1814年终：丹麦依基尔条约将挪威割让瑞典。' if KALMAR == 'union_1523' else '1523年终：克里斯蒂安二世被废（弗雷德里克一世治下之丹麦—挪威）。')
    NOTE[SWE] = ('Kingdom of the Swedes from Eric the Victorious (c. 970) and Olof Skötkonung, king of both Svear and Götar. In the Kalmar '
                 'Union (1397–1523) Sweden kept its own council, law and administration and was often ruled by its own kings and regents '
                 '(Charles VIII, the Stures).' + (
                     ' Gustav Vasa, regent from 1521, was elected king by the Riksdag at Strängnäs (1523), an internal change (§3.2, R2). '
                     'Later changes of government (Age of Liberty 1719, 1772, 1809, 1974) are phases (v1.4).' if KALMAR == 'union_1523' else ''),
                 '瑞典人之王国，始于胜利者埃里克（约970年）与兼领斯维尔人与约塔人之奥洛夫·斯科特科农。卡尔马联合期间（1397—1523年）瑞典保有本国参政院、法律与行政，'
                 '并常由本国国王与摄政统治（卡尔八世、斯图雷家族）。' + (
                     '1521年起任摄政之古斯塔夫·瓦萨于斯特兰奈斯国会当选国王（1523年），属内部更替（§3.2、R2）。此后政体变更（1719年自由时代、1772年、1809年、1974年）'
                     '均为阶段（v1.4）。' if KALMAR == 'union_1523' else ''),
                 '' if KALMAR == 'union_1523' else 'Ends 1523: Gustav Vasa elected king.', '' if KALMAR == 'union_1523' else '1523年终：古斯塔夫·瓦萨当选国王。')
else:
    NOTE[KAL] = ('Eric of Pomerania was crowned king of Denmark, Norway and Sweden at Kalmar (1397).', '波美拉尼亚的埃里克于卡尔马加冕为丹麦、挪威、瑞典三国国王（1397年）。',
                 'Ends 1523: Sweden left the union under Gustav Vasa.', '1523年终：瑞典在古斯塔夫·瓦萨治下脱离联合。')


def cur(pid, n=1, lang='en'):
    return next(s for s in d.spans(pid) if s['span_no'] == str(n))[f'note_{lang}']


# notes built on the S49 notes of merged polities
NOTE[FRA] = (cur(FRA) + ' The English kings\' claim (Treaty of Troyes, 1420; Henry VI crowned in Paris, 1431) did not interrupt the '
             'Valois kingdom, which kept its own king and government.',
             cur(FRA, lang='zh') + '英格兰国王之王位主张（1420年特鲁瓦条约；1431年亨利六世于巴黎加冕）未中断瓦卢瓦王国，其仍有本国国王与政府。',
             'Ends 1792: the monarchy was abolished and the First Republic proclaimed.', '1792年终：君主制废除，第一共和国成立。')
NOTE[HRE] = (cur(HRE) + ' Its kings, elected and from 1356 by seven electors, held the kingdoms of Italy and (from 1032) Burgundy as emperors.',
             cur(HRE, lang='zh') + '其国王经选举产生（1356年起由七选侯推选），作为皇帝兼领意大利王国与（1032年起）勃艮第王国。',
             'Ends 1806: Francis II abdicated and dissolved the Empire.', '1806年终：弗朗茨二世退位并解散帝国。')
_hun = {1849: ('Ends 1849: after the revolution was defeated, the historic constitution and the diet were suspended and Hungary was governed '
               'as provinces of the Austrian Empire (neo-absolutism); the constitution returned only with the Compromise of 1867, which '
               'created Austria-Hungary.', '1849年终：革命失败后，历史宪法与议会被中止，匈牙利作为奥地利帝国诸省受治（新专制主义）；1867年妥协方恢复宪法，并成立奥匈帝国。'),
        1867: ('Ends 1867: the Compromise created Austria-Hungary (the suspension of the constitution 1849–1867 is a phase).',
               '1867年终：妥协成立奥匈帝国（1849—1867年宪法中止为阶段）。'),
        1526: ('Ends 1526: Louis II fell at Mohács; the kingdom was divided between the Habsburgs, John Zápolya and the Ottomans.',
               '1526年终：路易二世战死于莫哈奇；王国为哈布斯堡家族、扎波利亚·亚诺什与奥斯曼人所分。')}
NOTE[HUN] = (cur(HUN) + (' After Mohács (1526) the diet elected both John Zápolya and Ferdinand I. The Habsburg kings ruled Royal Hungary, '
                         'and after 1699 the whole kingdom, as a separate realm with its own diet, laws and customs border (Regnum '
                         'Independens, 1790), in personal union with their other lands (§3.2 v1.15, as Portugal 1580–1640). Zápolya\'s '
                         'Eastern Hungarian Kingdom, later the Principality of Transylvania, is assessed separately (G09).' if HUNGARY_END != 1526 else ''),
             cur(HUN, lang='zh') + ('莫哈奇之战（1526年）后议会先后选立扎波利亚·亚诺什与斐迪南一世。哈布斯堡诸王统治王室匈牙利，1699年后统治全国，其为保有本国议会、法律与关税边界之'
                                     '独立王国（1790年“独立王国”条款），与其诸领地为共主联合（§3.2 v1.15，同1580—1640年之葡萄牙）。扎波利亚之东匈牙利王国（后为特兰西瓦尼亚公国）另行评估（G09）。'
                                     if HUNGARY_END != 1526 else ''),
             *_hun[HUNGARY_END])
_boh = {1749: ('Ends 1749: Maria Theresa dissolved the Bohemian Court Chancellery and merged its administration with Austria\'s ("Crown of '
               'Bohemia de facto dissolved"). Nominally a kingdom until 1918.', '1749年终：玛丽亚·特蕾西娅撤销波希米亚宫廷总理府，将其行政与奥地利合并（“波希米亚王冠事实上解体”）。名义上为王国至1918年。'),
        1627: ('Ends 1627: the Renewed Land Ordinance made the crown hereditary in the Habsburg house and subordinated the estates. Nominally '
               'a kingdom until 1918.', '1627年终：《新邦法》使王位由哈布斯堡家族世袭，并使等级会议屈从。名义上为王国至1918年。'),
        1620: ('Ends 1620: the estates\' revolt was crushed at White Mountain. Nominally a kingdom until 1918.',
               '1620年终：等级会议之起义于白山战役被镇压。名义上为王国至1918年。')}
NOTE[BOH] = (cur(BOH) + ' From 1526 the Habsburgs, elected by the estates, ruled Bohemia as a separate kingdom with its own diet and Bohemian '
             'Court Chancellery (§3.2 v1.15). The estates\' revolt (1618–1620; Frederick V elected) was crushed at White Mountain' +
             ('; the Renewed Land Ordinance (1627) made the crown hereditary in the Habsburg house.' if BOHEMIA_END == 1749 else '.'),
             cur(BOH, lang='zh') + '1526年起，经等级会议选立之哈布斯堡家族以波希米亚为保有本国议会与宫廷总理府之独立王国统治之（§3.2 v1.15）。等级会议之起义（1618—1620年；选立腓特烈五世）'
             '于白山战役被镇压' + ('；《新邦法》（1627年）使王位由哈布斯堡家族世袭。' if BOHEMIA_END == 1749 else '。'),
             *_boh[BOHEMIA_END])
if POLAND == 'merge':
    NOTE[CIV] = ('Mieszko I (c. 960), the first historical Piast ruler, attested from 963 (Widukind); baptised 966; "Civitas Schinesghe" in '
                 'the Dagome iudex (c. 991). The earlier Piasts (Siemowit, Lestek, Siemomysł) are known only from Gallus Anonymus and are not '
                 'entered. Bolesław I was crowned king (1025): one polity across the change of title (v1.7). The crisis of 1034–1039 (pagan '
                 'reaction, Bretislaus I\'s invasion) ' + ('is a gap.' if POLAND_GAP else 'is treated as continuous; Casimir I returned in 1039.') +
                 ' From Bolesław III\'s testament (1138) to 1320 Poland was divided among Piast dukes under a senior duke at Kraków (phases); '
                 'Władysław I was crowned king in 1320.',
                 '梅什科一世（约960年）为首位可考之皮亚斯特统治者，963年起见于维杜金德记载；966年受洗；《达戈美法官》（约991年）称“斯赫涅兹诺国”。更早之皮亚斯特诸王'
                 '（谢莫维特、莱谢克、谢莫梅斯尔）仅见于无名氏加卢斯，未录入。波列斯瓦夫一世加冕为王（1025年）：称号变更前后为同一政权（v1.7）。1034—1039年危机（异教反动、'
                 '布热季斯拉夫一世入侵）' + ('作中断处理。' if POLAND_GAP else '视为连续；卡西米尔一世于1039年归国。') +
                 '自波列斯瓦夫三世遗嘱（1138年）至1320年，波兰由克拉科夫之长公统领诸皮亚斯特公爵分治（阶段）；瓦迪斯瓦夫一世于1320年加冕为王。',
                 'Ends 1569: the Union of Lublin created the Polish–Lithuanian Commonwealth.', '1569年终：卢布林联合成立波兰立陶宛联邦。')
eng_w_end = {'split': ('Ends 1016: Cnut\'s conquest after Edmund Ironside\'s death (R2); Sweyn Forkbeard\'s rule (1013–1014) lasted under a year.',
                       '1016年终：铁臂埃德蒙卒后克努特征服（R2）；斯韦恩·叉须之统治（1013—1014年）不足一年。'),
             'keep': ('The Danish kings 1016–1042 (Cnut, Harold Harefoot, Harthacnut) are a phase. Ends 1066: Norman conquest.',
                      '1016—1042年之丹麦诸王（克努特、飞毛腿哈罗德、哈撒克努特）为阶段。1066年终：诺曼征服。')}
eng_w_end['strict'] = eng_w_end['split']
NOTE[ENG_W] = (cur(ENG_W), cur(ENG_W, lang='zh')) + ((eng_w_end[ENGLAND_1016]) if ENGLAND_1016 == 'keep' else ())
if 'anglo_danish' in NEW:
    NOTE[NEW['anglo_danish']] = ('Cnut of Denmark took the whole kingdom after Edmund Ironside\'s death (30 November 1016) and was crowned in '
                                 '1017: an external conquest by a Danish house (R2), as in 1066. He ruled England with Denmark (from 1019) and '
                                 'Norway (1028–1035) in the North Sea Empire, keeping English law and the witan; his sons Harold Harefoot and '
                                 'Harthacnut followed.',
                                 '丹麦之克努特于铁臂埃德蒙卒（1016年11月30日）后据有全国，1017年加冕：丹麦王室之外部征服（R2），同1066年。他兼领丹麦（1019年起）与挪威'
                                 '（1028—1035年），构成北海帝国，沿用英格兰法律与贤人会议；其子飞毛腿哈罗德与哈撒克努特继之。',
                                 'Ends 1042: Harthacnut died and Edward the Confessor of the House of Wessex was chosen king.',
                                 '1042年终：哈撒克努特卒，威塞克斯王室之忏悔者爱德华被推为王。')
if 'edward' in NEW:
    NOTE[NEW['edward']] = ('Edward the Confessor, son of Æthelred, was chosen king after 25 years of Danish rule; kept separate under the strict '
                           'reading of §3.3 (5).', '丹麦统治25年后埃塞尔雷德之子忏悔者爱德华被推为王；依§3.3第5条之严格解读另列。',
                           'Ends 1066: Norman conquest.', '1066年终：诺曼征服。')
if 'commonwealth' in NEW:
    NOTE[NEW['commonwealth']] = ('The Rump Parliament abolished the monarchy and the House of Lords (1649) and declared England a Commonwealth; '
                                 'Scotland (1651–1654) and Ireland were conquered and united with it. Oliver Cromwell ruled as Lord Protector '
                                 'under the Instrument of Government (1653), followed by his son Richard (1658–1659); the restored Rump and the '
                                 'Long Parliament recalled Charles II.',
                                 '残缺议会废除君主制与上议院（1649年），宣布英格兰为共和国；苏格兰（1651—1654年）与爱尔兰被征服并入。奥利弗·克伦威尔依《政府约法》任护国公'
                                 '（1653年），其子理查德继之（1658—1659年）；恢复之残缺议会与长期议会召回查理二世。',
                                 'Ends 1660: the Restoration.', '1660年终：王政复辟。')
NOTE[SCO] = None
if KALMAR in ('union', 'union_1523'):
    base_en, base_zh = cur(NOR).split(' Ends 1397')[0], cur(NOR, lang='zh').split('1397年终')[0]
    if KALMAR == 'union_1523':
        NOTE[NOR] = (base_en + ' From 1380 it shared its kings with Denmark, and in the Kalmar Union (1397–1533) also with Sweden, as a separate '
                     'kingdom with its own council and law (§3.2 v1.15).', base_zh + '1380年起与丹麦共戴一君，卡尔马联合期间（1397—1533年）亦与瑞典共主，仍为保有本国参政院与法律之独立王国（§3.2 v1.15）。',
                     'Ends 1537: Christian III\'s charter (1536) declared Norway a Danish province, and the Norwegian council of the realm was '
                     'abolished after Archbishop Olav Engelbrektsson fled (1537). Nominally a kingdom until 1814.',
                     '1537年终：克里斯蒂安三世之即位宪章（1536年）宣布挪威为丹麦行省，奥拉夫·恩格尔布雷克松大主教出逃（1537年）后挪威王国参政院被废。名义上为王国至1814年。')
    else:
        NOTE[NOR] = (base_en + ' From 1380 it shared its kings with Denmark, and in the Kalmar Union also with Sweden (§3.2 v1.15).',
                     base_zh + '1380年起与丹麦共戴一君，卡尔马联合期间亦与瑞典共主（§3.2 v1.15）。',
                     'Ends 1523: Christian II deposed (Denmark–Norway).', '1523年终：克里斯蒂安二世被废（丹麦—挪威）。')
if IRISH == 'surrender':
    NOTE[LEI] = ('Kings of the Laigin from Crimthann mac Énnai (d. 483); earlier kings are legendary. After the Norman invasion (1169–1171) '
                 'Strongbow held most of Leinster; the Mac Murchada Caomhánach kept the kingship in a rump kingdom in the south-east, poorly '
                 'recorded 1175–1282.', '伦斯特诸王自克里蒙·麦克恩纳伊（卒于483年）起；更早诸王属传说。诺曼入侵（1169—1171年）后斯特朗博据伦斯特大部；'
                 '麦克默罗·卡瓦纳家族于东南残存王国保持王位，1175—1282年记载稀少。',
                 'Ends 1550: after the clan\'s surrender and regrant (1543), Cathaoir mac Airt publicly renounced the title of Mac Murchada '
                 '(Dublin, 4 November 1550; Baron Ballyanne 1554), as Thomond (1543) and Desmond (1565) ended. Kings chosen later in rebellion '
                 '(Criomthann, 1557–1582; Domhnall Spáinneach, 1595–1603) are nominal.',
                 '1550年终：家族交出再授（1543年）后，卡希尔·麦克阿尔特于都柏林公开放弃“麦克默罗”称号（1550年11月4日；1554年封巴利安男爵），与托蒙德（1543年）、'
                 '德斯蒙德（1565年）之终结同例。其后于叛乱中推立之国王（克里蒙，1557—1582年；多姆纳尔·斯帕因尼克，1595—1603年）属名义。')

if NOTES:
    live = alive()
    for pid, base in NOTE.items():
        if pid not in live or base is None:
            continue
        sp = d.spans(pid)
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
            kw = {'certainty': ''} if n > 1 and s['certainty'] else {}
            span(pid, n, note_en=en, note_zh=zh, **kw)
    # Scotland: the old end note moves to the new last span
    if INTERREGNUM:
        n2_en, n2_zh = cur(SCO, 2).split(' Ends 1707')[0], cur(SCO, 2, 'zh').split('1707年终')[0]
        span(SCO, 2, note_en=n2_en, note_zh=n2_zh)
        c = GAPS[(SCO, 1660)]
        span(SCO, 3, note_en=f'After a gap (1651–1660: {c[0]}), {c[2]} Ends 1707: the Acts of Union created the Kingdom of Great Britain.',
             note_zh=f'经中断（1651—1660年：{c[1]}）后，{c[3]}1707年终：联合法令成立大不列颠王国。')
    # spans not given a note above still get a source check
    for pid in [p for p in B2 + TOUCHED + list(NEW.values()) if p in live]:
        for s in d.spans(pid):
            if s['source'] != W:
                span(pid, int(s['span_no']))

    def nm(pid, t, en, zh, a='', b='', **kw):
        if pid in live:
            d.add_name(pid, t, en, zh, start=a, end=b, source=W, **kw)
    nm(ARL, 'official', 'Kingdom of Burgundy', '勃艮第王国', ARLES_START, 1032)
    if ARLES_START == 888:
        nm(ARL, 'historiographic', 'Kingdom of Upper Burgundy', '上勃艮第王国', 888, 933)
    nm(ICE, 'alternative', 'Icelandic Free State', '冰岛自由邦')
    nm(FAD, 'alternative', 'Northern Powys', '北波伊斯')
    nm(WEN, 'alternative', 'Southern Powys', '南波伊斯')
    nm(TEU, 'alternative', 'Monastic State of the Teutonic Knights', '条顿骑士团修道国')
    if HUNGARY_END != 1526:
        nm(HUN, 'historiographic', 'Royal Hungary', '王室匈牙利', 1526, 1699)
    if POLAND == 'merge':
        nm(CIV, 'official', 'Duchy of Poland', '波兰公国', 960, 1025)
        nm(CIV, 'alternative', 'Civitas Schinesghe', '斯赫涅兹诺国', 960, 1025, note_en='Name in the Dagome iudex (c. 991)', note_zh='见于《达戈美法官》（约991年）')
    if KALMAR == 'union_1523':
        nm(DEN, 'historiographic', 'Denmark–Norway', '丹麦—挪威', 1537, 1814)
    if 'commonwealth' in NEW:
        cw = NEW['commonwealth']
        nm(cw, 'official', 'Commonwealth of England', '英格兰共和国', 1649, 1653)
        nm(cw, 'official', 'Commonwealth of England, Scotland and Ireland', '英格兰、苏格兰和爱尔兰共和国', 1653, 1660)
        nm(cw, 'historiographic', 'The Protectorate', '护国公体制', 1653, 1659)
    CODES = {TEU: 'POL;RUS;LTU', HUN: 'HUN;SVK;ROU;SRB;UKR;AUT', BOH: 'CZE;POL;DEU', ARL: 'FRA;CHE', SWE: 'SWE;FIN'}
    for pid, c in CODES.items():
        if pid in live:
            d.set_polity(pid, present_day_codes=c, source=W)

d.save()
print('S50 done; polities:', len(d.t['polities']), 'unions:', len(d.t['unions']))
