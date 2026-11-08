"""S63 — Stage 2.14 close, batch C3: composite monarchies and personal unions (proposed).

Settles the composite-monarchy items left open since S44–S59 under standards §3.2 v1.15 (personal unions) and the I5
significance filter: the Commonwealth realms, Castile/Aragon and the Monarchy of Spain to the Nueva Planta decrees,
Austria's start, Philip II's jure uxoris kingship of England, the Lancastrian dual monarchy, Brandenburg in Prussia and
`member_of` relations to the Holy Roman Empire. One switch per decision, set to the recommendation.
The proposed standards amendment (v1.23) is in the session report and is written into docs/standards.md only on approval.
Facts checked against English Wikipedia (November 2026): see notes/sessions/2026-11-07-S63-C3-composite-monarchies.md.

Run from the repo root:  python changes/S63_C3_unions.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S63) -------------------------------------------------------------------------------------------
REALMS = 'one'          # D1: 'one' = one personal union "Commonwealth realms" (UK + every realm while it shared the monarch);
                        #     'pairs' = one union per realm with the United Kingdom; 'none' = not recorded
IRELAND = 1949          # D1a: 1949 = Irish Free State 1931–1937 and Ireland 1937–1949 (External Relations Act: the king acted
                        #      for Ireland abroad until the Republic of Ireland Act); 1936 = Irish Free State to the removal of
                        #      the king from the constitution (December 1936) only
SPAIN = 'strict'        # D2: 'strict' = Castile, the Monarchy of Spain and Bourbon Spain one polity 1230–1873 (Nueva Planta =
                        #     incorporation of Aragon into Castile); Crown of Aragon continues to the Nueva Planta decrees;
                        #     'union1716' = Castile + Monarchy of Spain 1230–1716, Bourbon Kingdom of Spain a new polity from 1716;
                        #     'keep' = 1516 convention kept (notes only)
ARAGON_END = 1716       # D2a (strict, union1716): 1716 = last Nueva Planta decree (Catalonia, 16 January 1716);
                        #     1707 = Council of Aragon abolished and the decrees for Aragon and Valencia (June–July 1707)
AUSTRIA = 1453          # D3: 1453 = start kept (archducal dignity = the filter's counterpart of an electoral vote), with the
                        #     v1.18 nominal-start label 1156; 1438 = from Albert V's election as King of the Romans
PHILIP = 'union'        # D4: 'union' = England and the Spanish crowns 1554–1558 (Philip jure uxoris, as Navarre–France
                        #     1284); 'none'
LANCASTER = 'note'      # D5: 'note' = no union (Henry VI never held the French kingdom; rival claim noted on both sides);
                        #     'union' = England–France 1422–1453 recorded as a contested union
BRANDENBURG = 1701      # D6: 1701 = Electorate of Brandenburg added 1356–1701 (filter: electoral dignity, as Saxony 1356),
                        #     union with Prussia 1618–1701, then treated as part of the Prussian kingdom; 1806 = to the end of
                        #     the Empire; 'none' = no entry (status quo, note only)
HRE = 'estates'         # D7: 'estates' = `member_of` HRE for the included polities while Imperial Estates (seat and vote in the
                        #     Diet); 'none'

d = Data('.', session='S63')
W = 'enwiki'
HREID = 'P00338'
UK, CAN, AUS, NZL, ZAF, IFS, IRL = 'P00859', 'P01029', 'P01049', 'P01055', 'P01058', 'P01085', 'P01107'
CAS, ARA, MSP, BSP = 'P00579', 'P00539', 'P00773', 'P00855'
AUT, BOH, HUN, SAX, BAV, HAN, HES, BAD, WUR = 'P00726', 'P00355', 'P00367', 'P00659', 'P00823', 'P00852', 'P00918', 'P00929', 'P00933'
SAV, OSC, DUT, PRU = 'P00702', 'P01430', 'P00812', 'P00780'
ENG, FRA, NAPS, SIC = 'P00487', 'P00339', 'P01424', 'P00521'


def alive():
    return {p['polity_id'] for p in d.t['polities']}


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


def ruler(pid, en, zh, a, b, title, role='monarch', why='', **kw):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=a, end=b, source=W, reason=why, **kw)


def span1(pid, n=1):
    return [s for s in d.spans(pid) if s['span_no'] == str(n)][0]


def add_note(pid, en, zh, n=1):
    s = span1(pid, n)
    d.set_span(pid, n, source=W, note_en=(s['note_en'] + ' ' + en).strip(), note_zh=(s['note_zh'] + zh).strip())


def new_phase_copy(pid, src, start, end, en, zh, why):
    """A new phase with the grades of phase `src` copied (Stage 3 re-rates)."""
    q = dict(src)
    q.update({'phase_id': d.next_phase_id(pid), 'start': str(start), 'end': str(end), 'name_en': en, 'name_zh': zh,
              'note_en': '', 'note_zh': '', 'legacy_score': ''})
    d.t['phases'].append(q)
    for n in ('ratings', 'measures'):
        for r in [r for r in d.t[n] if r['scope_id'] == src['phase_id']]:
            d.t[n].append({**r, 'scope_id': q['phase_id']}); d._touch(n)
    d._touch('phases')
    d._note('split_phase', f'{src["phase_id"]};{q["phase_id"]}', f'{d.label(pid)}: new phase {en} {start}–{end} (grades copied '
            f'from {src["phase_id"]}). {why}', W)
    return q['phase_id']


def set_rel(frm, to, typ, **fields):
    r = next(x for x in d.t['relations'] if x['from_id'] == frm and x['to_id'] == to and x['type'] == typ)
    old = dict(r); r.update({k: str(v) for k, v in fields.items()}); d._touch('relations')
    d._note('set_relation', f'{frm}->{to}', f'{typ} {old["start"]}–{old["end"]} -> {r["start"]}–{r["end"]}; {r["note_en"]}', W)


def union_row(uid):
    return next(u for u in d.t['unions'] if u['union_id'] == uid)


def set_union(uid, **fields):
    u = union_row(uid); u.update(fields); d._touch('unions')
    d._note('set_union', uid, f'{u["name_en"]}: ' + ', '.join(fields), W)


def set_member(uid, pid, start, **fields):
    m = next(x for x in d.t['union_members'] if x['union_id'] == uid and x['polity_id'] == pid and x['start'] == str(start))
    old = f'{m["start"]}–{m["end"]}'
    m.update({k: str(v) for k, v in fields.items()}); d._touch('union_members')
    d._note('set_union_member', f'{uid};{pid}', f'{old} -> {m["start"]}–{m["end"] or "present"}', W)


# ---- D1 Commonwealth realms --------------------------------------------------------------------------------------------------
REALM_LIST = [  # (polity, start, end) — membership = the years the polity shared the British monarch
    (CAN, 1931, ''), (ZAF, 1931, 1961), (AUS, 1942, ''), (NZL, 1947, ''),
    ('P01122', 1947, 1950), ('P01123', 1947, 1956), ('P01129', 1948, 1972), ('P01152', 1957, 1960),
    ('P01160', 1960, 1963), ('P01180', 1961, 1971), ('P01179', 1961, 1962), ('P01190', 1962, ''),
    ('P01186', 1962, 1976), ('P01183', 1962, 1963), ('P01193', 1963, 1964), ('P01198', 1964, 1966),
    ('P01199', 1964, 1974), ('P01205', 1965, 1970), ('P01208', 1966, 1970), ('P01209', 1966, 2021),
    ('P01216', 1968, 1992), ('P01228', 1970, 1987), ('P01242', 1973, ''), ('P01206', 1973, ''),
    ('P01245', 1974, ''), ('P01247', 1974, ''), ('P01256', 1975, ''), ('P01271', 1978, ''), ('P01272', 1978, ''),
    ('P01277', 1979, ''), ('P01278', 1979, ''), ('P01282', 1981, ''), ('P01281', 1981, ''), ('P01284', 1983, ''),
]
REALM_NOTE = {'P01206': ('Through the Realm of New Zealand (the King in right of New Zealand)', '经新西兰王国（新西兰国王）'),
              'P01247': ('Through the Realm of New Zealand (the King in right of New Zealand)', '经新西兰王国（新西兰国王）')}
IRL_ROWS = [(IFS, 1931, 1937, 'The king was removed from the constitution in December 1936 but kept, under the External Relations '
             'Act (1936), the accreditation of diplomats and the signing of treaties', '1936年12月国王自宪法删除，但依《对外关系法》（1936年）'
             '仍负责派遣使节与签署条约'),
            (IRL, 1937, 1949, 'The president was head of state at home; the king acted for Ireland in external relations under the '
             'External Relations Act until the Republic of Ireland Act (in force 18 April 1949)', '对内以总统为国家元首；依《对外关系法》'
             '国王代表爱尔兰处理对外关系，至《爱尔兰共和国法》（1949年4月18日生效）止')] if IRELAND == 1949 else \
           [(IFS, 1931, 1936, 'Ends with the removal of the king from the constitution (11 December 1936)', '至1936年12月11日国王自宪法删除止')]

if REALMS == 'one':
    members = [(UK, 1931, '')]
    for pid, a, b in REALM_LIST:
        members.append((pid, a, b) + REALM_NOTE.get(pid, ()))
    members += IRL_ROWS
    d.add_union('Commonwealth realms', '英联邦王国', members, source=W,
                note_en='Sovereign states that share the British monarch, each as its own crown (the divisible Crown), from the '
                        'Statute of Westminster (1931): each dominion and later realm is a member from the year it became a '
                        'polity (standards I2 v1.22) until it became a republic or adopted its own monarchy (R1). Rhodesia '
                        '(1965–1970) is not a member: the Queen did not accept the title its regime gave her. Earlier British '
                        'personal unions are recorded separately (England–Scotland, Great Britain–Hanover).',
                note_zh='共戴英国君主之诸主权国家，各为独立王冠（王权可分），自《威斯敏斯特法令》（1931年）起：各自治领及其后之王国自成为政体之年'
                        '（标准I2 v1.22）起为成员，至改行共和或另立君主止（R1）。罗得西亚（1965—1970年）不计：女王未接受其政权所奉称号。'
                        '更早之英国共主邦联另行记录（英格兰—苏格兰、大不列颠—汉诺威）。')
elif REALMS == 'pairs':
    for pid, a, b in REALM_LIST + [(x[0], x[1], x[2]) for x in IRL_ROWS]:
        P = d.polity(pid)
        d.add_union(f'United Kingdom and {P["name_en"]}', f'英国—{P["name_zh"]}联合', [(UK, a, b), (pid, a, b)], source=W,
                    note_en='Commonwealth realm sharing the British monarch (S63 D1 alternative)',
                    note_zh='与英国共戴一君之英联邦王国（S63 D1备选）')

# ---- D2 Castile, Aragon and the Monarchy of Spain ---------------------------------------------------------------------------------
ARA_RULERS = [  # Aragonese numbering, Spanish numbering as alternative name (as Spanish Naples, S46)
    ('Joanna', '胡安娜', 1516, 1555, {'alt_name_en': 'Joanna of Castile', 'alt_name_zh': '卡斯蒂利亚的胡安娜',
                                       'note_en': 'Co-queen with her son, confined at Tordesillas', 'note_zh': '与其子共治，幽居托尔德西利亚斯'}),
    ('Charles I', '卡洛斯一世', 1516, 1556, {'alt_name_en': 'Charles V, Holy Roman Emperor', 'alt_name_zh': '神圣罗马皇帝查理五世'}),
    ('Philip I', '腓力一世', 1556, 1598, {'alt_name_en': 'Philip II of Spain', 'alt_name_zh': '西班牙腓力二世'}),
    ('Philip II', '腓力二世', 1598, 1621, {'alt_name_en': 'Philip III of Spain', 'alt_name_zh': '西班牙腓力三世'}),
    ('Philip III', '腓力三世', 1621, 1665, {'alt_name_en': 'Philip IV of Spain', 'alt_name_zh': '西班牙腓力四世'}),
    ('Charles II', '卡洛斯二世', 1665, 1700, {}),
    ('Philip IV', '腓力四世', 1700, ARAGON_END, {'alt_name_en': 'Philip V of Spain', 'alt_name_zh': '西班牙腓力五世'}),
]
ARA_RIVAL = ('Charles III', '卡洛斯三世', 1705, 1714 if ARAGON_END == 1716 else 1707,
             {'alt_name_en': 'Archduke Charles, later Emperor Charles VI', 'alt_name_zh': '卡尔大公，后为皇帝查理六世',
              'note_en': 'Habsburg claimant recognised in Aragon and Valencia (1705–1707), Catalonia and Majorca (to 1714–1715)',
              'note_zh': '哈布斯堡王位主张者，获阿拉贡与瓦伦西亚（1705—1707年）、加泰罗尼亚与马略卡（至1714—1715年）承认'})

if SPAIN in ('strict', 'union1716'):
    cas_end = '1873' if SPAIN == 'strict' else str(ARAGON_END)
    # Castile absorbs the Monarchy of Spain (and in 'strict' the Bourbon kingdom)
    d.merge(CAS, MSP, source=W, reason_en='the Monarchy of Spain was a composite monarchy of Castile and Aragon (v1.15); Castile '
            'continues through the accession of Charles I (S63 D2)', reason_zh='西班牙君主国为卡斯蒂利亚与阿拉贡之复合君主国（v1.15）；'
            '卡斯蒂利亚于查理一世继位后延续（S63 D2）')
    if SPAIN == 'strict':
        d.merge(CAS, BSP, source=W, reason_en='a new house by inheritance is a phase (R2); the Nueva Planta decrees incorporated '
                'Aragon into Castile, which continues as the Kingdom of Spain (S63 D2)', reason_zh='继承而来之新王室为阶段（R2）；新基本法令'
                '将阿拉贡并入卡斯蒂利亚，后者延续为西班牙王国（S63 D2）')
    for r in d.t['retired_ids']:      # earlier retirements pointing at an ID retired now (V19: no chains)
        if r['replaced_by'] in (MSP, BSP) and r['id'] not in (MSP, BSP) and (r['replaced_by'] == MSP or SPAIN == 'strict'):
            d._note('set_retired', r['id'], f'replaced_by {r["replaced_by"]} -> {CAS} (S63 merge)', W)
            r['replaced_by'] = CAS; d._touch('retired_ids')
    d.join_spans(CAS, source=W, reason='one polity across 1516' + (' and 1700' if SPAIN == 'strict' else '') + ' (S63 D2)')
    if SPAIN == 'union1716':
        # Castile ends with the Nueva Planta decrees; the Bourbon kingdom starts then as the unified state (v1.19 b)
        d.set_span(CAS, 1, end=ARAGON_END, source=W)
        ruler(CAS, 'Philip V', '腓力五世', 1700, ARAGON_END, 'title.king', why='Bourbon king of Castile before the Nueva Planta decrees')
        p5 = rid(BSP, 'Philip V', 1700)
        d.set_ruler(p5, start=ARAGON_END, source=W, reason='clipped to the span (A.7)')
        d.set_span(BSP, 1, start=ARAGON_END, source=W)
        for m in [m for m in d.t['union_members'] if m['polity_id'] == BSP and int(m['start']) < ARAGON_END]:
            old = f'{m["start"]}–{m["end"]}'
            if m['end'] == '' or int(m['end']) > ARAGON_END:      # straddles the cut: the later part stays with BSP
                d.t['union_members'].append({**m, 'start': str(ARAGON_END)})
                m['end'] = str(ARAGON_END)
            m['polity_id'] = CAS; d._touch('union_members')
            d._note('set_union_member', f'{m["union_id"]};{CAS}', f'{BSP} {old} rekeyed to {CAS} (before {ARAGON_END})', W)
        d.add_relation(CAS, BSP, 'merged_into', start=ARAGON_END, source=W, note_en='Nueva Planta decrees: the crowns united in one state',
                       note_zh='新基本法令：诸王冠合为一国')
    d.set_ruler(rid(CAS, 'Joanna I', 1504), end=1555, source=W, reason='queen of Castile until her death; co-queen with Charles I from 1516',
                note_en='Co-queen with her son from 1516, confined at Tordesillas', note_zh='1516年起与其子共治，幽居托尔德西利亚斯')
    if SPAIN == 'strict':
        d.set_polity(CAS, name_en='Kingdom of Spain', name_zh='西班牙王国', qualifier_en='to 1873', qualifier_zh='至1873年', source=W)
        d.add_name(CAS, 'historiographic', 'Crown of Castile', '卡斯蒂利亚联合王国', start=1230, end=ARAGON_END, source=W)
        d.add_name(CAS, 'conventional', 'Kingdom of Spain', '西班牙王国', start=ARAGON_END, end=1873, source=W)
    else:
        d.set_polity(CAS, name_en='Crown of Castile', name_zh='卡斯蒂利亚联合王国', source=W)
    d.add_name(CAS, 'historiographic', 'Monarchy of Spain', '西班牙君主国', start=1516, end=1700, source=W,
               note_en='Monarquía Hispánica', note_zh='Monarquía Hispánica')
    en = ('Crown of Castile, from the definitive union of Castile and León under Ferdinand III (1230). The Trastámara usurpation (1369) '
          'was by a bastard of the royal house (§3.2, R2 internal). Isabella I and Ferdinand II ruled Castile and Aragon in a personal '
          'union from 1479; Charles I inherited both crowns (1516). The Monarchy of Spain was a composite monarchy: Castile, which '
          'held the Indies, kept its own laws, Cortes and councils beside the Crown of Aragon, and Sicily, Naples and Portugal '
          '(1580–1640) were linked to it in personal unions (v1.15, S63). ')
    zh = ('卡斯蒂利亚联合王国，自斐迪南三世时卡斯蒂利亚与莱昂永久合并（1230年）起算。特拉斯塔马拉篡位（1369年）出自王室庶子（§3.2，R2内部）。'
          '伊莎贝拉一世与斐迪南二世自1479年以共主邦联并治卡斯蒂利亚与阿拉贡；1516年查理一世兼承两王冠。西班牙君主国为复合君主国：领有美洲之'
          '卡斯蒂利亚与阿拉贡联合王国各保法律、议会与御前会议，西西里、那不勒斯与葡萄牙（1580—1640年）以共主邦联相连（v1.15，S63）。')
    if SPAIN == 'strict':
        en += ('Philip V of Bourbon inherited by the will of Charles II (1700): a new house by inheritance is a phase (R2). The Nueva '
               f'Planta decrees (1707–{ARAGON_END}) abolished the institutions of the Crown of Aragon and extended Castile\'s laws and '
               'councils to it: an incorporation, so Castile continues as the Kingdom of Spain (S63, as Bohemia into Austria 1749). '
               'After the Bayonne abdications (1808) Napoleon installed Joseph Bonaparte, but the juntas, the Supreme Central Junta '
               '(1808–1810) and the Regency with the Cortes of Cádiz (1810–1814) governed in the name of the captive Ferdinand VII and '
               'held part of Spain and the Indies: capital lost, territory held, not a gap (§3.3a). Ferdinand returned (1813–1814) '
               'and restored absolutism. The revolution of 1868 and the election of Amadeo I (1870) stay inside (§3.4). Ends with the '
               'First Republic (1873)')
        zh += ('波旁家族之腓力五世依卡洛斯二世遗嘱继位（1700年）：继承而来之新王室为阶段（R2）。新基本法令（1707—'
               f'{ARAGON_END}年）废除阿拉贡联合王国之制度，推行卡斯蒂利亚法律与御前会议：属并入，故卡斯蒂利亚延续为西班牙王国（S63，'
               '同1749年波希米亚并入奥地利）。1808年巴约讷退位后拿破仑扶立约瑟夫·波拿巴，但各地洪他、最高中央洪他（1808—1810年）及'
               '摄政会议与加的斯议会（1810—1814年）以被囚之费尔南多七世名义施政，据有西班牙部分地区与美洲属地：失首都而保有领土，不计中断'
               '（§3.3a）。费尔南多1813—1814年回国并恢复专制。1868年革命与阿马德奥一世当选（1870年）仍在其内（§3.4）。1873年第一共和国而止')
    else:
        en += (f'Philip V of Bourbon inherited by the will of Charles II (1700). Ends with the Nueva Planta decrees (1707–{ARAGON_END}), '
               'which united the crowns into the Kingdom of Spain (v1.19 (b), S63 alternative)')
        zh += (f'波旁家族之腓力五世依卡洛斯二世遗嘱继位（1700年）。新基本法令（1707—{ARAGON_END}年）将诸王冠合为西班牙王国而止'
               '（v1.19 (b)，S63备选）')
    d.set_span(CAS, 1, note_en=en, note_zh=zh, source=W)

    # Aragon continues to the Nueva Planta decrees
    last = d.phases(ARA)[-1]
    d.set_span(ARA, 1, end=ARAGON_END, source=W, note_en=(
        'Crown of Aragon, from Alfonso II, heir of Aragon and Barcelona (1162). The Compromise of Caspe chose Ferdinand of Antequera '
        '(1412, §3.2). From 1479 its kings were also kings of Castile (personal union, v1.15); its realms kept their own Cortes, laws '
        'and coinage and, from 1494, their own Council of Aragon under the Habsburg kings. In the War of the Spanish Succession they '
        'recognised the Habsburg claimant Charles III (Aragon and Valencia 1705–1707, Catalonia to 1714). Ends with the Nueva Planta '
        f'decrees, which abolished its institutions and laws (Council of Aragon 1707; Valencia and Aragon 1707, Majorca 1715, '
        f'Catalonia {"1716" if ARAGON_END == 1716 else "1716: after the Council of Aragon was abolished in 1707 the remaining realms were held by the claimant or under Castilian councils"}; S63, v1.15)'),
        note_zh=(
        '阿拉贡联合王国，自兼承阿拉贡与巴塞罗那之阿方索二世（1162年）起算。卡斯佩协定选立安特克拉之斐迪南（1412年，§3.2）。1479年起其国王兼'
        '卡斯蒂利亚国王（共主邦联，v1.15）；诸王国各保议会、法律与货币，哈布斯堡王朝下自1494年并设阿拉贡御前会议。西班牙王位继承战争中承认'
        '哈布斯堡王位主张者卡洛斯三世（阿拉贡与瓦伦西亚1705—1707年，加泰罗尼亚至1714年）。新基本法令废除其制度与法律而止（1707年撤销阿拉贡'
        '御前会议；瓦伦西亚与阿拉贡1707年、马略卡1715年、加泰罗尼亚1716年；S63，v1.15）'))
    d.set_phase(last['phase_id'], end=1516, source=W, reason='phase cut at the Habsburg accession (S63 D2)')
    new_phase_copy(ARA, last, 1517, ARAGON_END, 'Habsburg Composite Monarchy and Nueva Planta', '哈布斯堡复合君主国与新基本法令',
                   'continuation to the Nueva Planta decrees (S63 D2)')
    for en_, zh_, a, b, kw in ARA_RULERS:
        ruler(ARA, en_, zh_, a, b, 'title.king', why='king of Aragon to the Nueva Planta decrees (S63 D2)', **kw)
    en_, zh_, a, b, kw = ARA_RIVAL
    ruler(ARA, en_, zh_, a, b, 'title.king', role='rival_claimant', why='War of the Spanish Succession (S63 D2)', **kw)
    target = CAS if SPAIN == 'strict' else 'P00855'
    set_rel(ARA, CAS, 'merged_into', **({'start': ARAGON_END, 'note_en': 'Nueva Planta decrees', 'note_zh': '新基本法令'}
                                       if SPAIN == 'strict' else {'start': ARAGON_END}))
    if SPAIN == 'union1716':
        r = next(x for x in d.t['relations'] if x['from_id'] == ARA and x['to_id'] == CAS and x['type'] == 'merged_into')
        r['to_id'] = BSP; r['note_en'] = 'Nueva Planta decrees'; r['note_zh'] = '新基本法令'
    # union of Castile and Aragon: Catholic Monarchs and the Spanish Habsburgs/Bourbons to the Nueva Planta decrees
    set_union('U0004', name_en='Castile and Aragon', name_zh='卡斯蒂利亚—阿拉贡联合',
              note_en='Isabella I of Castile and Ferdinand II of Aragon (1479), then Charles I (1516) and his Habsburg and Bourbon '
                      'successors held both crowns, which kept separate laws, Cortes and councils (a composite monarchy, the Monarchy '
                      f'of Spain) until the Nueva Planta decrees (1707–{ARAGON_END}) abolished the institutions of the Crown of Aragon.',
              note_zh='卡斯蒂利亚女王伊莎贝拉一世与阿拉贡国王斐迪南二世（1479年），其后查理一世（1516年）及其哈布斯堡、波旁继承人兼领两王冠，'
                      f'两者各保法律、议会与御前会议（复合君主国，即西班牙君主国），至新基本法令（1707—{ARAGON_END}年）废除阿拉贡联合王国之制度止。')
    set_member('U0004', ARA, 1479, end=ARAGON_END)
    set_member('U0004', CAS, 1479, end=ARAGON_END)
else:
    add_note(ARA, '(S63: the 1516 convention is kept; a strict reading of v1.15 would continue the crown to the Nueva Planta decrees.)',
             '（S63：保留1516年之惯例；严格依v1.15则延续至新基本法令。）')

# ---- D3 Austria ------------------------------------------------------------------------------------------------------------------
if AUSTRIA == 1453:
    add_note(AUT, 'Nominal start: 1156 (Duchy of Austria, Privilegium Minus; counted from the archducal dignity of 1453, the '
                  'significance filter\'s counterpart of an electoral vote, v1.18, S63).',
             '名义起始：1156年（奥地利公国，《小特许状》；自1453年大公尊位起算，即重要性筛选中与选帝侯资格相当之尊位，v1.18，S63）。')
else:
    d.set_span(AUT, 1, start=1438, source=W)
    ruler(AUT, 'Albert V', '阿尔布雷希特五世', 1438, 1439, 'title.duke_gongjue',
          why='duke of Austria from 1404; counted from his election as King of the Romans (S63 D3 alternative)',
          alt_name_en='Albert II of Germany', alt_name_zh='德意志国王阿尔布雷希特二世')
    d.set_ruler(rid(AUT, 'Ladislaus the Posthumous', 1453), start=1440, source=W, reason='duke from his birth (1440) under the '
                'guardianship of Frederick V (S63 D3 alternative)')
    ruler(AUT, 'Frederick V', '腓特烈五世', 1440, 1452, 'title.duke_gongjue', role='regent', why='guardian of Ladislaus')
    d.add_name(AUT, 'official', 'Duchy of Austria', '奥地利公国', start=1438, end=1453, source=W)
    add_note(AUT, 'Counted from 1438 (S63 D3 alternative): Albert V\'s election as King of the Romans began the Habsburgs\' near-continuous '
                  'hold on the imperial crown. Nominal start: 1156 (Duchy of Austria, Privilegium Minus; v1.18).',
             '自1438年起算（S63 D3备选）：阿尔布雷希特五世当选罗马人国王，哈布斯堡家族自此几乎连续据有帝位。名义起始：1156年（奥地利公国，'
             '《小特许状》；v1.18）。')
    d.add_union_member('U0026', AUT, 1438, 1439, source=W, note_en='Albert V of Austria, king of Hungary and Bohemia (1437/1438–1439)',
                       note_zh='奥地利阿尔布雷希特五世兼匈牙利与波希米亚国王（1437/1438—1439年）')

# ---- D4 Philip II jure uxoris -----------------------------------------------------------------------------------------------------
if PHILIP == 'union':
    sp = CAS if SPAIN != 'keep' else MSP
    mem = [(ENG, 1554, 1558, 'Philip king jure uxoris with Mary I (Queen Mary\'s Marriage Act, 1554); his powers were limited by the act',
            '腓力依妻权与玛丽一世共为国王（1554年《玛丽女王婚姻法》）；其权力受该法限制'),
           (NAPS, 1554, 1558), (SIC, 1554, 1558), (sp, 1556, 1558)]
    if SPAIN != 'keep':
        mem.append((ARA, 1556, 1558))
    d.add_union('England and the Spanish crowns (Philip and Mary)', '英格兰—西班牙诸王冠联合（腓力与玛丽）', mem, source=W,
                note_en='Philip of Spain, made king of Naples and Sicily by his father (1554), married Mary I (25 July 1554) and was '
                        'proclaimed king of England with her; he became king of Spain in 1556. The union ended at Mary\'s death '
                        '(17 November 1558). Marriage is a ground of personal union under v1.15, as Navarre–France (1284).',
                note_zh='西班牙之腓力由其父立为那不勒斯与西西里国王（1554年），与玛丽一世成婚（1554年7月25日）并与其同称英格兰国王；1556年即西班牙'
                        '王位。玛丽死（1558年11月17日）而联合终。依v1.15，婚姻为共主邦联之成因，同纳瓦拉—法兰西（1284年）。')

# ---- D5 Lancastrian dual monarchy -------------------------------------------------------------------------------------------------
if LANCASTER == 'note':
    add_note(ENG, 'Henry VI\'s French crown (Treaty of Troyes 1420, crowned in Paris 1431; Lancastrian rule in northern France to 1453) '
                  'is a rival claim, not a personal union: the Valois kingdom kept its own king (S63).',
             '亨利六世之法兰西王冠（1420年特鲁瓦条约，1431年于巴黎加冕；兰开斯特王朝统治法国北部至1453年）为王位主张而非共主邦联：瓦卢瓦王国'
             '仍有本国国王（S63）。')
else:
    d.add_union('England and France (Lancastrian dual monarchy)', '英格兰—法兰西联合（兰开斯特双元君主国）',
                [(ENG, 1422, 1453), (FRA, 1422, 1453)], source=W,
                note_en='Contested: Henry VI was king of France under the Treaty of Troyes (crowned in Paris 1431) and ruled northern '
                        'France until 1453, while Charles VII held the rest (S63 D5 alternative).',
                note_zh='有争议：亨利六世依特鲁瓦条约为法兰西国王（1431年于巴黎加冕），统治法国北部至1453年，查理七世据有其余（S63 D5备选）。')

# ---- D6 Brandenburg ---------------------------------------------------------------------------------------------------------------
BRA = None
if BRANDENBURG != 'none':
    end = BRANDENBURG
    note_en = ('Margraviate of Brandenburg, counted from the Golden Bull (25 December 1356), which confirmed its margrave as a prince-'
               'elector (I5 significance filter, as Saxony 1356). Nominal start: 1157 (Albert the Bear styled himself margrave of '
               'Brandenburg; v1.18). Ruled by the Wittelsbachs, the Luxembourgs (1373–1415; pawned to Jobst of Moravia 1388–1411) and '
               'from 1415 the Hohenzollerns, who moved the capital to Berlin. From 1618 its electors were also dukes of Prussia, a '
               'separate state outside the Empire (personal union, v1.15, S63). ')
    note_zh = ('勃兰登堡边区，自金玺诏书（1356年12月25日）确认其边区伯为选帝侯起算（I5重要性筛选，同1356年萨克森）。名义起始：1157年（大熊阿尔布雷希特'
               '自称勃兰登堡边区伯；v1.18）。先后由维特尔斯巴赫家族、卢森堡家族（1373—1415年；1388—1411年典押予摩拉维亚的约布斯特）及1415年起之霍亨索伦'
               '家族统治，后者迁都柏林。1618年起其选帝侯兼任帝国以外之普鲁士公爵（共主邦联，v1.15，S63）。')
    if end == 1701:
        note_en += ('Ends 1701: after Elector Frederick III was crowned King in Prussia (18 January 1701), Brandenburg was treated de facto '
                    'as part of the Prussian kingdom, though it remained an electorate of the Empire until 1806')
        note_zh += ('1701年终：选帝侯腓特烈三世加冕为普鲁士国王（1701年1月18日）后，勃兰登堡事实上被视为普鲁士王国之一部分，惟名义上仍为帝国选侯国至1806年')
    else:
        note_en += ('Ends 1806 with the Holy Roman Empire, when Brandenburg was formally integrated into Prussia (S63 D6 alternative; '
                    'from 1701 it was treated de facto as part of the Prussian kingdom)')
        note_zh += ('1806年随神圣罗马帝国解体而终，正式并入普鲁士（S63 D6备选；1701年起事实上被视为普鲁士王国之一部分）')
    phases = [{'name_en': 'Wittelsbach and Luxembourg Electorate', 'name_zh': '维特尔斯巴赫与卢森堡选侯国', 'start': 1356, 'end': 1415},
              {'name_en': 'Early Hohenzollern Consolidation', 'name_zh': '霍亨索伦早期巩固', 'start': 1416, 'end': 1539},
              {'name_en': 'Reformation and Inheritances', 'name_zh': '宗教改革与继承', 'start': 1540, 'end': 1618},
              {'name_en': 'Thirty Years\' War and the Great Elector', 'name_zh': '三十年战争与大选帝侯', 'start': 1619, 'end': 1688},
              {'name_en': 'Royal Ambition', 'name_zh': '谋求王位', 'start': 1689, 'end': 1701}]
    if end == 1806:
        phases.append({'name_en': 'Core Province of the Prussian Kingdom', 'name_zh': '普鲁士王国核心领地', 'start': 1702, 'end': 1806})
    BRA = d.add_polity(fields={'name_en': 'Electorate of Brandenburg', 'name_zh': '勃兰登堡选侯国', 'region_id': 'reg.central_europe',
                               'present_day_codes': 'DEU;POL', 'founder_en': 'Louis II', 'founder_zh': '路易二世', 'evidence_tier': 'A'},
                       spans=[{'start': 1356, 'end': end, 'note_en': note_en, 'note_zh': note_zh}],
                       phases=phases,
                       ratings={'area': 'D', 'pop': 'D', 'econ': 'C', 'mil': 'C', 'cult': 'C', 'tech': 'C', 'gov': 'B', 'soc': 'C',
                                'note_en': 'Provisional (S63); re-rate in Stage 3', 'note_zh': '暂定（S63）；第三阶段重评'},
                       attributes=[{'attribute': 'ethnic_group', 'value_id': 'eth.german', 'role': 'ruling'},
                                   {'attribute': 'language', 'value_id': 'lang.german', 'role': 'official'},
                                   {'attribute': 'religion', 'value_id': 'rel.catholicism', 'role': 'official', 'start': '1356',
                                    'end': '1539'},
                                   {'attribute': 'religion', 'value_id': 'rel.protestantism', 'role': 'official', 'start': '1539',
                                    'end': str(end), 'is_primary': 'false'},
                                   {'attribute': 'capital', 'value_id': 'place.berlin', 'role': 'seat'}],
                       source=W, reason_en='prince-electorate missing from the data (I5 filter: electoral vote from 1356, as Saxony; S63 D6)')
    BR = [('Louis II', '路易二世', 1356, 1365, {'alt_name_en': 'Louis the Roman', 'alt_name_zh': '罗马人路易',
                                                'note_en': 'Margrave from 1351', 'note_zh': '1351年起为边区伯'}),
          ('Otto V', '奥托五世', 1365, 1373, {'alt_name_en': 'Otto the Lazy', 'alt_name_zh': '懒惰者奥托',
                                              'note_en': 'Co-margrave with Louis from 1351; sold Brandenburg to Charles IV (1373)',
                                              'note_zh': '1351年起与路易共治；1373年将勃兰登堡售予查理四世'}),
          ('Wenceslaus', '瓦茨拉夫', 1373, 1378, {'note_en': 'Son of Emperor Charles IV', 'note_zh': '皇帝查理四世之子'}),
          ('Sigismund', '西吉斯蒙德', 1378, 1388, {'note_en': 'Pawned the march to his cousin Jobst (1388)', 'note_zh': '1388年将边区典押予其堂兄约布斯特'}),
          ('Jobst', '约布斯特', 1388, 1411, {'alt_name_en': 'Jobst of Moravia', 'alt_name_zh': '摩拉维亚的约布斯特'}),
          ('Sigismund', '西吉斯蒙德', 1411, 1415, {'note_en': 'Second tenure, after Jobst\'s death', 'note_zh': '约布斯特死后再度领有'}),
          ('Frederick I', '腓特烈一世', 1415, 1440, {'note_en': 'Hohenzollern burgrave of Nuremberg; governor from 1411, elector 1415, invested 1417',
                                                      'note_zh': '霍亨索伦家族纽伦堡城堡伯爵；1411年起为总督，1415年为选帝侯，1417年受封'}),
          ('Frederick II', '腓特烈二世', 1440, 1470, {'alt_name_en': 'Frederick Irontooth', 'alt_name_zh': '铁牙腓特烈'}),
          ('Albert III', '阿尔布雷希特三世', 1470, 1486, {'alt_name_en': 'Albert Achilles', 'alt_name_zh': '阿喀琉斯阿尔布雷希特'}),
          ('John', '约翰', 1486, 1499, {'alt_name_en': 'John Cicero', 'alt_name_zh': '西塞罗约翰'}),
          ('Joachim I', '约阿希姆一世', 1499, 1535, {'alt_name_en': 'Joachim Nestor', 'alt_name_zh': '涅斯托尔约阿希姆'}),
          ('Joachim II', '约阿希姆二世', 1535, 1571, {'alt_name_en': 'Joachim Hector', 'alt_name_zh': '赫克托耳约阿希姆',
                                                       'note_en': 'Introduced the Lutheran Reformation (1539)', 'note_zh': '1539年推行路德宗改革'}),
          ('John George', '约翰·格奥尔格', 1571, 1598, {}),
          ('Joachim Frederick', '约阿希姆·腓特烈', 1598, 1608, {}),
          ('John Sigismund', '约翰·西吉斯蒙德', 1608, 1619, {'note_en': 'Inherited the Duchy of Prussia (1618)', 'note_zh': '1618年继承普鲁士公国'}),
          ('George William', '格奥尔格·威廉', 1619, 1640, {}),
          ('Frederick William', '腓特烈·威廉', 1640, 1688, {'alt_name_en': 'the Great Elector', 'alt_name_zh': '大选帝侯'}),
          ('Frederick III', '腓特烈三世', 1688, 1701 if end == 1701 else 1713,
           {'note_en': 'King in Prussia as Frederick I from 1701; elector until his death (1713)',
            'note_zh': '1701年起为普鲁士国王腓特烈一世；任选帝侯至1713年去世'})]
    if end == 1806:
        BR += [('Frederick William I', '腓特烈·威廉一世', 1713, 1740, {}), ('Frederick II', '腓特烈二世', 1740, 1786,
               {'alt_name_en': 'Frederick the Great', 'alt_name_zh': '腓特烈大王'}),
               ('Frederick William II', '腓特烈·威廉二世', 1786, 1797, {}), ('Frederick William III', '腓特烈·威廉三世', 1797, 1806, {})]
    for en_, zh_, a, b, kw in BR:
        ruler(BRA, en_, zh_, a, b, 'title.elector', why='electors of Brandenburg (S63 D6)', **kw)
    d.add_union('Brandenburg and Prussia', '勃兰登堡—普鲁士联合', [(BRA, 1618, end), (PRU, 1618, end)], source=W,
                note_en='John Sigismund, Elector of Brandenburg, inherited the Duchy of Prussia (27 August 1618), a Polish fief until '
                        '1657 and outside the Empire. The Hohenzollern lands kept their own estates and governments under common central '
                        'councils' + (' until Prussia was raised to a kingdom (1701), after which Brandenburg was treated de facto as part '
                                      'of it.' if end == 1701 else ' until the end of the Empire (1806).'),
                note_zh='勃兰登堡选帝侯约翰·西吉斯蒙德继承普鲁士公国（1618年8月27日），该公国至1657年为波兰封地，且在帝国之外。霍亨索伦诸领地在共同'
                        '中央会议之下各保等级会议与政府' + ('，至普鲁士升为王国（1701年）后勃兰登堡事实上被视为其一部分。' if end == 1701
                                                    else '，至帝国终结（1806年）止。'))
    d.add_relation(BRA, PRU, 'merged_into', start=end, source=W,
                   note_en='Treated as part of the Prussian kingdom' if end == 1701 else 'Formally integrated with the end of the Empire',
                   note_zh='被视为普鲁士王国之一部分' if end == 1701 else '帝国终结时正式并入')
    s = span1(PRU)
    d.set_span(PRU, 1, source=W, note_en=s['note_en'].replace('(Brandenburg-Prussia; Brandenburg has no entry of its own)',
               f'(Brandenburg-Prussia, a personal union with the Electorate of Brandenburg to {end}, S63)'),
               note_zh=s['note_zh'].replace('（勃兰登堡-普鲁士；勃兰登堡无单独条目）', f'（勃兰登堡-普鲁士，与勃兰登堡选侯国共主邦联至{end}年，S63）'))
else:
    add_note(PRU, '(S63: Brandenburg is kept without an entry of its own; a strict reading of v1.15 and the filter would add the '
                  'Electorate of Brandenburg from 1356.)', '（S63：勃兰登堡仍不单列；严格依v1.15与筛选标准则应自1356年列入勃兰登堡选侯国。）')

# ---- D7 member_of the Holy Roman Empire --------------------------------------------------------------------------------------------
if HRE == 'estates':
    aut_start = 1438 if AUSTRIA == 1438 else 1453
    rows = [(BOH, 1002, 1749, 'Imperial State from Vladivoj\'s enfeoffment (1002); elector (Golden Bull 1356)',
             '自弗拉迪沃伊受封（1002年）为帝国等级；选帝侯（1356年金玺诏书）'),
            (AUT, aut_start, 1806, 'Austrian Circle; the Habsburg crowns of Hungary and (to 1749) Bohemia are recorded separately',
             '奥地利行政区；哈布斯堡家族之匈牙利与（至1749年）波希米亚王冠另行记录'),
            (SAX, 1356, 1806, 'Elector', '选帝侯'),
            (BAV, 1623, 1704, 'Elector', '选帝侯'), (BAV, 1714, 1806, 'Restored after the imperial ban (1714)', '1714年解除帝国禁令后恢复'),
            (HAN, 1692, 1803, 'Elector (ninth electorate)', '选帝侯（第九选侯国）'),
            (HES, 1803, 1806, 'Elector (1803)', '选帝侯（1803年）'), (BAD, 1803, 1806, 'Elector (1803)', '选帝侯（1803年）'),
            (WUR, 1803, 1806, 'Elector (1803)', '选帝侯（1803年）'),
            (SAV, 1416, 1796, 'Seat in the Council of Princes; Savoy ceded to France (Treaty of Paris, 1796)',
             '诸侯院有席位；萨伏依割让法国（1796年巴黎条约）'),
            (OSC, 1291, 1648, 'De facto separate after the Swabian War (1499); exemption recognised at Westphalia (1648)',
             '施瓦本战争（1499年）后事实上分离；威斯特伐利亚和约（1648年）承认其豁免'),
            (DUT, 1581, 1648, 'Burgundian Circle; independence recognised at Münster (1648)', '勃艮第行政区；明斯特和约（1648年）承认独立')]
    if BRA:
        rows.append((BRA, 1356, BRANDENBURG, 'Elector', '选帝侯'))
        if BRANDENBURG == 1701:
            rows.append((PRU, 1701, 1806, 'Through the Electorate of Brandenburg, treated as part of the kingdom from 1701; ducal/royal '
                         'Prussia itself lay outside the Empire', '经勃兰登堡选侯国（1701年起视为王国一部分）；普鲁士本土在帝国之外'))
    else:
        rows.append((PRU, 1618, 1806, 'Through the Electorate of Brandenburg (no entry of its own); Prussia itself lay outside the Empire',
                     '经勃兰登堡选侯国（无单独条目）；普鲁士本土在帝国之外'))
    for pid, a, b, en_, zh_ in rows:
        d.add_relation(pid, HREID, 'member_of', start=a, end=b, source=W, note_en=en_, note_zh=zh_)

d.save()
print('S63 done; polities:', len(d.t['polities']), 'unions:', len(d.t['unions']), 'union members:', len(d.t['union_members']),
      'rulers:', len(d.t['rulers']), 'relations:', len(d.t['relations']), 'spans:', len(d.t['spans']), 'new:', BRA)
