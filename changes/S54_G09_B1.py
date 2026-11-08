"""S54 — Stage 2.12, regional pass G09 East Europe and the Americas, batch B1: East Europe before 1500 (24 sheet rows)
plus Wallachia and Moldavia (moved to G09 in S12) and the Muscovite/Russian state under v1.19 (Tsardom 1547, Empire 1721).

Old Great Bulgaria, the Khazars, Kievan Rus' and the Rus principalities (Polotsk, Volhynia, Chernigov, Pereyaslavl, Smolensk,
Galicia, Vladimir-Suzdal, Ryazan, Kiev, Novgorod, Galicia-Volhynia, Tver, Moscow, Nizhny Novgorod-Suzdal, Pskov), the Golden
Horde and its successor khanates (Kazan, Crimea, Astrakhan, Nogai), the Grand Duchy of Lithuania; Wallachia (to 1716) and
Moldavia (to 1711). Spans checked against English Wikipedia (November 2026).
Rules: I1, I2, I5 (V1–V3, the Golden Horde/Rus vassal model of S30), §3.2, §3.3, §3.3a (dependency gaps), v1.19 (elevations of
title), the Francia 843 and Mongol 1260 precedents.
Decisions are switches below (see notes/sessions/2026-11-07-S54-G09-B1.md). Values are the approved choices (Xuhui, S54: all recommendations approved).

Run from the repo root:  python changes/S54_G09_B1.py   then  python scripts/validate.py
"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S54) -----------------------------------------------------------------------------------------
NOTES = True                  # D1: source and bilingual note on every B1 span; circa starts (Old Great Bulgaria, Khazars, Lithuania,
                              #     Nogai); names; relations (D17)
KIEV = 'split'                # D2: 'split' = Kievan Rus' ends 1132 (death of Mstislav I; disintegration, as Francia 843); the
                              #     Principality of Kiev 1132–1240 is its successor and keeps the grand princes (the 42 duplicate
                              #     rows 1132–1240 leave Kievan Rus'); 'merge' = Kiev folded into Kievan Rus' 882–1240 (§3.2:
                              #     territorial loss under the same throne)
APPANAGE = True               # D3: Rus principalities count from the year their own line held them (V1); before that the
                              #     grand prince appointed and moved their princes: Polotsk c. 945–978 / 1001–1127 / 1132–1307,
                              #     Chernigov from 1097 (Liubech), Volhynia from 1154; Smolensk 1125, Galicia 1124,
                              #     Vladimir-Suzdal 1125, Ryazan 1129 kept. False = keep the legacy starts
PEREYASLAVL = 'remove'        # D4: 'remove' = never had a line of its own (seat of Kiev's heir, then appanage of Suzdal's
                              #     princes; V1 fails throughout); 'keep' = keep 1132–1239
CHERNIGOV_END = 1362          # D5: 1362 = Algirdas installs his son Dmitry Korybut (V1); nominally to 1402. 1402 = keep
SMOLENSK_GAP = True           # D6: gap 1395–1401 (Vytautas took Smolensk; Yury restored 1401 with Ryazan's help, §3.3)
VLADIMIR_END = 1331           # D7: 1331 = from Ivan Kalita the grand-princely title and domain were held by Moscow's princes
                              #     (Nizhny Novgorod 1360–1363), no government of its own; nominally to 1389. 1389 = keep
RYAZAN_GAP = True             # D8: gap 1207–1212 (Vsevolod III held the princes captive and put his son in Ryazan)
HORDE_START = 1260            # D9: 1260 = as the Chagatai Khanate and the Ilkhanate (khanates independent after Möngke's death);
                              #     1242 = Batu's return and Sarai; 1225 = keep (ulus of Jochi inside the Mongol Empire)
RUSSIA_1547 = 'merge'         # D10: 'merge' = Grand Principality of Moscow + Tsardom of Russia one polity (v1.19: Ivan IV's
                              #     coronation as tsar changed the title only); 'separate' = status quo
RUSSIA_1721 = 'merge'         # D11: 'merge' = Tsardom + Russian Empire one polity (v1.19, the case named in the standards: the
                              #     Senate and colleges of 1711–1718 preceded the title); 'separate' = status quo
KAZAN_GAPS = True             # D12: dependency gaps 1487–1505 and 1518–1521 (khans installed by Moscow; Muhammad Amin's break 1505)
CRIMEA_END = 1777             # D13: 1777 = Şahin Giray installed and kept by Russian troops (I2/V1); nominally to 1783. 1783 = keep
ASTRAKHAN_END = 1554          # D14: 1554 = Ivan IV installs Dervish Ali (V1); annexed 1556. 1556 = keep
DANUBIAN = True               # D15: Wallachia to 1716 and Moldavia to 1711 (S12: Phanariot appointment), with rulers and phases
RUS_UNIONS = 'none'           # D16: 'none' = seats held by princes of another Rus principality (Vladimir under Tver and Moscow,
                              #     Kiev under Suzdal or Galicia) are not v1.15 unions (the khan or the senior prince granted them);
                              #     'record' = Tver–Vladimir (1304–1318, 1322–1327) and Moscow–Vladimir (1318–1322)
RELATIONS = True              # D17

d = Data('.', session='S54')
W = 'enwiki'

OGB, KHZ, KR, POL, VOL, CHE, PER, SMO = 'P00274', 'P00280', 'P00358', 'P00413', 'P00437', 'P00463', 'P00481', 'P00482'
GAL, VSU, RYA, KIE, NOV, GV, GH, LIT = 'P00514', 'P00516', 'P00520', 'P00523', 'P00525', 'P00553', 'P00573', 'P00584'
TVE, MOS, NNS, PSK, KAZ, CRI, AST, NOG = 'P00589', 'P00600', 'P00643', 'P00651', 'P00716', 'P00718', 'P00734', 'P00744'
TSA, RUE, WAL, MOL = 'P00794', 'P00871', 'P00633', 'P00646'
MONG, OTT, BUL1, PLC = 'P00561', 'P00621', 'P00293', 'P00804'
B1 = [OGB, KHZ, KR, POL, VOL, CHE, PER, SMO, GAL, VSU, RYA, KIE, NOV, GV, GH, LIT, TVE, MOS, NNS, PSK, KAZ, CRI, AST, NOG,
      WAL, MOL]


def alive():
    return {p['polity_id'] for p in d.t['polities']}


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


def drop(pid, name, start, why):
    d.delete_ruler(rid(pid, name, start), source=W, reason=why)


def trim_start(pid, year, why):
    """Rulers before a later start: rows ending by `year` go, rows crossing it are clipped (A.7)."""
    for r in list(d.rulers(pid)):
        if r['start'] and int(r['start']) < year:
            if d._end(r['end']) <= year:
                d.delete_ruler(r['ruler_id'], source=W, reason=why)
            else:
                d.set_ruler(r['ruler_id'], start=year, source=W, reason='clipped to the span (A.7). ' + why)


def trim_end(pid, year, why):
    for r in list(d.rulers(pid)):
        if r['end'] and d._end(r['end']) > year:
            if int(r['start']) >= year and not (int(r['start']) == year == d._end(r['end'])):
                d.delete_ruler(r['ruler_id'], source=W, reason=why)
            else:
                d.set_ruler(r['ruler_id'], end=year, source=W, reason='clipped to the span (A.7). ' + why)


def gap(pid, last, resume, en, zh, note_en, note_zh):
    d.add_gap(pid, last_year=last, resume_year=resume, source=W, reason_en=en, reason_zh=zh, note_en=note_en, note_zh=note_zh)


def ruler(pid, en, zh, a, b, title, role='monarch', why='reign added (span extended)', **kw):
    if '（' in zh:                                   # schema v1.3: epithets go to alt_name_zh, not into name_zh (V20)
        base, epi = zh.rstrip('）').split('（')
        zh, kw['alt_name_zh'] = base, epi + base
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=a, end=b, source=W, reason=why, **kw)


def join_rows(pid, name, first_start, second_start, why):
    a, b = rid(pid, name, first_start), rid(pid, name, second_start)
    end = next(r['end'] for r in d.t['rulers'] if r['ruler_id'] == b)
    d.set_ruler(a, end=end, source=W, reason=why)
    d.delete_ruler(b, source=W, reason='same tenure as ' + a + ' (merged polities)')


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
            return p['phase_id'], q['phase_id']
    raise SystemExit(f'{pid}: no phase covers {at}')


def phase_named(pid, start, en, zh, why='phase renamed after a boundary change'):
    for p in d.phases(pid):
        if p['start'] == str(start):
            d.set_phase(p['phase_id'], name_en=en, name_zh=zh, source=W, reason=why)
            return p['phase_id']
    raise SystemExit(f'{pid}: no phase starting {start}')


def merge_into(keep, absorb, en, zh, why):
    d.merge(keep, absorb, source=W, reason_en=en, reason_zh=zh)
    d.join_spans(keep, source=W, reason=why)


def nm(pid, t, en, zh, a='', b='', **kw):
    if pid in alive():
        d.add_name(pid, t, en, zh, start=a, end=b, source=W, **kw)


# ---- D2 Kievan Rus' and the Principality of Kiev ------------------------------------------------------------------------
if KIEV == 'split':
    span(KR, end=1132, drop_phases=True)
    trim_end(KR, 1132, 'grand princes from 1132 belong to the Principality of Kiev (P00523); duplicate rows (S54 D2)')
else:
    for r in list(d.rulers(KIE)):
        d.delete_ruler(r['ruler_id'], source=W, reason='duplicate of the Kievan Rus\' row for the same reign (S54 D2 merge)')
    span(KR, end=1132, drop_phases=True)
    merge_into(KR, KIE, 'Kiev 1132–1240 is the same throne and house as Kievan Rus\' (§3.2: territorial loss)',
               '1132—1240年基辅为同一王位与王室（§3.2：领土丧失不分立）', 'one polity 882–1240')

# ---- D3/D4 Rus appanage principalities ----------------------------------------------------------------------------------
if APPANAGE:
    # Polotsk: Rogvolod c. 945–978; conquered by Vladimir; the Izyaslavichi from 1001; Mstislav's deportation 1127–1132
    drop(POL, 'Rogneda', 978, 'Rogneda was Vladimir I\'s consort, not a ruler of Polotsk (S54 D3)')
    drop(POL, 'Iziaslav', 988, 'Izyaslav held Polotsk as his father Vladimir I\'s appointee (978–1001 vassal period, S54 D3)')
    drop(POL, 'David', 1129, 'appointee during the Kievan occupation 1127–1132 (S54 D3)')
    drop(POL, 'Iziaslav', 1129, 'Izyaslav Mstislavich, Mstislav I\'s son, governed Polotsk for Kiev 1129–1132 (S54 D3)')
    span(POL, start_precision='circa', certainty='disputed')
    gap(POL, 978, 1001, 'Vladimir I conquered Polotsk and killed Rogvolod (c. 978); his son Izyaslav held it as an appointee',
        '弗拉基米尔一世攻取波洛茨克（约978年），其子伊贾斯拉夫以受封者身份领有',
        'After a dependency gap (978–1001: conquered by Vladimir I of Kiev, who installed his son Izyaslav), the principality resumes with Izyaslav\'s son Bryachislav (1001), whose line — Rogvolod\'s descendants through Rogneda — held Polotsk thereafter as izgoi, excluded from the Kievan succession and at war with Kiev (1021, 1067).',
        '经依附中断（978—1001年：基辅弗拉基米尔一世攻取，立其子伊贾斯拉夫）后，伊贾斯拉夫之子布里亚切斯拉夫（1001年）继立；此系（经罗格涅达为罗格沃洛德后裔）此后世守波洛茨克，被排除于基辅继承之外，并与基辅交战（1021、1067年）。')
    gap(POL, 1127, 1132, 'Mstislav I of Kiev subdued Polotsk and deported its princes to Byzantium (1129)',
        '基辅姆斯季斯拉夫一世征服波洛茨克并将其诸王公流放拜占庭（1129年）',
        'After a gap (1127–1132: Mstislav I of Kiev subdued Polotsk, deported its princes to Byzantium in 1129 and ruled it through his son), the Polotsk house returned after Mstislav\'s death (1132). Lithuanian princes held the throne from the mid-13th century (Tautvilas 1252); ends 1307, annexed by the Grand Duchy of Lithuania. Nominally continued as a Lithuanian principality until the 1390s.',
        '经中断（1127—1132年：基辅姆斯季斯拉夫一世征服波洛茨克，1129年将其诸王公流放拜占庭，由其子统治）后，姆斯季斯拉夫死后（1132年）波洛茨克王室复归。13世纪中叶起立陶宛王公据其位（陶特维拉斯，1252年）；1307年终：并入立陶宛大公国。名义上作为立陶宛属公国延续至14世纪90年代。')
    # rulers around the gaps (Rogvolod II ends 1127)
    d.set_ruler(rid(POL, 'Rogvolod II', 1101), end=1127, source=W, reason='clipped to the span (A.7): Mstislav\'s campaign 1127')
    # Chernigov from 1097
    for nme, st in (('Oleg I', 1094),):
        drop(CHE, nme, st, 'after Liubech (1097) Oleg held Novgorod-Seversky; Davyd took Chernigov (S54 D3)')
    trim_start(CHE, 1097, 'before 1097 the grand prince assigned Chernigov (S54 D3)')
    span(CHE, start=1097, drop_phases=True)
    # Volhynia from 1154
    trim_start(VOL, 1154, 'before 1154 Volhynia was assigned by the Kievan grand prince (S54 D3)')
    for r in [r for r in d.rulers(VOL) if r['start'] == '1154' and r['end'] == '1154']:
        d.delete_ruler(r['ruler_id'], source=W, reason='reign ended in 1154 (S54 D3)')
    span(VOL, start=1154, drop_phases=True)
    # Smolensk from 1125 (Rostislav Mstislavich; Wikipedia: established 1125)
    trim_start(SMO, 1125, 'before 1125 the grand prince assigned Smolensk (S54 D3)')
    span(SMO, start=1125, drop_phases=True)
    for pid, en, zh in ((CHE, 'Davyd Sviatoslavich', '达维德·斯维亚托斯拉维奇'), (VOL, 'Izyaslav II Mstislavich', '伊贾斯拉夫二世·姆斯季斯拉维奇'),
                        (SMO, 'Rostislav I', '罗斯季斯拉夫一世')):
        d.set_polity(pid, founder_en=en, founder_zh=zh, source=W)

if PEREYASLAVL == 'remove':
    d.remove_polity(PER, source=W,
                    reason_en='Fails I5 V1 throughout: Pereyaslavl had no line of its own. The Kievan grand prince assigned it (from 1113 the seat of the heir to Kiev), and from 1155 it was an appanage of the Suzdal princes (S54 D4)',
                    reason_zh='始终不符I5之V1：佩列亚斯拉夫无自身世系。由基辅大公分封（1113年起为基辅储君之座），1155年起为苏兹达尔诸王公之封地（S54 D4）')
else:
    trim_start(PER, 1132, 'from the disintegration of Kievan Rus\' (S54 D4 keep)')
    span(PER, start=1132, drop_phases=True)

# ---- D5 Chernigov end -------------------------------------------------------------------------------------------------
if CHERNIGOV_END != 1402:
    span(CHE, end=CHERNIGOV_END, drop_phases=True)
    trim_end(CHE, CHERNIGOV_END, 'Lithuanian appanage princes after 1362 (S54 D5)')

# ---- D6 Smolensk gap --------------------------------------------------------------------------------------------------
if SMOLENSK_GAP:
    gap(SMO, 1395, 1401, 'Vytautas of Lithuania took Smolensk and captured Gleb (1395); Lithuanian governors',
        '立陶宛维陶塔斯攻取斯摩棱斯克并俘格列布（1395年），立陶宛派总督治理',
        'After a gap (1395–1401: Vytautas of Lithuania seized Smolensk and governed it through his lieutenants), Yury Svyatoslavich, son of the last independent prince, retook the city with Ryazan\'s help (1401) (§3.3: same house, 6 years). Ends 1404, when Vytautas took Smolensk again and annexed it to Lithuania.',
        '经中断（1395—1401年：立陶宛维陶塔斯夺取斯摩棱斯克，以总督治理）后，末代独立王公之子尤里·斯维亚托斯拉维奇在梁赞援助下收复该城（1401年）（§3.3：同一王室，6年）。1404年终：维陶塔斯再取斯摩棱斯克，并入立陶宛。')

# ---- D7 Vladimir-Suzdal end -----------------------------------------------------------------------------------------------
if VLADIMIR_END != 1389:
    span(VSU, end=VLADIMIR_END, drop_phases=True)
    trim_end(VSU, VLADIMIR_END, 'from 1331 the grand-princely title was held by the princes of Moscow (and Nizhny Novgorod '
             '1360–1363), who are listed under their own principalities (S54 D7)')

# ---- D8 Ryazan gap ------------------------------------------------------------------------------------------------------
if RYAZAN_GAP:
    drop(RYA, 'Yaroslav II of Ryazan', 1208, 'Yaroslav Vsevolodovich was installed by his father Vsevolod III of Vladimir '
         '(S54 D8)')
    gap(RYA, 1207, 1212, 'Vsevolod III of Vladimir held the Ryazan princes captive and put his son in Ryazan (1207–1208), then burnt it',
        '弗拉基米尔弗谢沃洛德三世拘押梁赞诸王公，立其子于梁赞（1207—1208年），后焚其城',
        'After a gap (1207–1212: Vsevolod III of Vladimir held the princes of Ryazan captive, installed his son Yaroslav and burnt the city in 1208), the Ryazan princes were released after Vsevolod\'s death and returned (1212) (§3.3: same house). Vassal of the Golden Horde from 1237; ends 1521, annexed by Vasily III of Moscow.',
        '经中断（1207—1212年：弗拉基米尔弗谢沃洛德三世拘押梁赞诸王公，立其子雅罗斯拉夫，1208年焚城）后，弗谢沃洛德死后梁赞诸王公获释复位（1212年）（§3.3：同一王室）。1237年起为金帐汗国藩属；1521年终：为莫斯科瓦西里三世吞并。')

# ---- D9 Golden Horde start ------------------------------------------------------------------------------------------------
if HORDE_START != 1225:
    span(GH, start=HORDE_START, drop_phases=True)
    trim_start(GH, HORDE_START, 'before the khanates became independent the khans of the ulus of Jochi were princes of the '
               'Mongol Empire (S54 D9)')
    phase_named(GH, HORDE_START, 'Independence and Imperial Apex', '独立与鼎盛')
    d.set_polity(GH, founder_en='Berke', founder_zh='别儿哥', source=W)

# ---- D10/D11 Moscow, Tsardom, Empire (v1.19) --------------------------------------------------------------------------------
RUS = MOS
if RUSSIA_1547 == 'merge':
    merge_into(MOS, TSA, 'v1.19: the coronation of Ivan IV as tsar (1547) changed the ruler\'s title without a new state form or '
               'fundamental law; one state from the Principality of Moscow', 'v1.19：伊凡四世加冕沙皇（1547年）仅改君号，无新国体或根本法；'
               '自莫斯科公国起为同一国家', 'one polity across 1547')
    join_rows(MOS, 'Ivan IV', 1533, 1547, 'one reign across the 1547 coronation (S54 D10)')
else:
    RUS = TSA
if RUSSIA_1721 == 'merge':
    merge_into(RUS, RUE, 'v1.19: Peter I\'s assumption of the title of emperor (1721) followed the Senate (1711) and the colleges '
               '(1717–1718); no new state form or fundamental law came with it (the R1 example withdrawn in v1.19)',
               'v1.19：彼得一世称帝（1721年）在设立枢密院（1711年）与委员会（1717—1718年）之后；未伴随新国体或根本法（v1.19撤回之R1例）',
               'one polity across 1721')
    join_rows(RUS, 'Peter the Great', 1682, 1721, 'one reign across the 1721 imperial title (S54 D11)')
if RUSSIA_1547 == 'merge' or RUSSIA_1721 == 'merge':
    if RUSSIA_1721 == 'merge':
        d.set_polity(RUS, name_en='Russian Empire', name_zh='俄罗斯帝国', source=W)
    else:
        d.set_polity(RUS, name_en='Tsardom of Russia', name_zh='俄罗斯沙皇国', source=W)
    if RUS == MOS:
        d.set_polity(RUS, founder_en='Daniel of Moscow', founder_zh='莫斯科的丹尼尔', source=W)

# ---- D12 Kazan gaps ------------------------------------------------------------------------------------------------------
if KAZAN_GAPS:
    drop(KAZ, 'Muhammad Amin', 1487, 'installed by Ivan III (dependency gap 1487–1505, S54 D12)')
    drop(KAZ, 'Shah-Ali', 1518, 'Kasimov khan installed by Vasily III (dependency gap 1518–1521, S54 D12)')
    for nme, st in (('Mamuq', 1495), ('Abd al-Latif', 1496)):
        drop(KAZ, nme, st, 'reign inside the dependency gap 1487–1505 (S54 D12)')
    d.set_ruler(rid(KAZ, 'Muhammad Amin', 1502), start=1505, source=W, reason='independent rule from his break with Moscow (1505)')
    gap(KAZ, 1487, 1505, 'Ivan III took Kazan and installed Muhammad Amin (1487); a Muscovite protectorate',
        '伊凡三世攻取喀山，立穆罕默德·阿明（1487年）；为莫斯科保护国',
        'After a dependency gap (1487–1505: Ivan III took Kazan and installed Muhammad Amin as his client; the khans were named in Moscow, while the Kazan beys kept the administration), Muhammad Amin broke with Moscow (1505), sacked the Russian merchants and defeated Vasily III\'s army (1506).',
        '经依附中断（1487—1505年：伊凡三世攻取喀山，立穆罕默德·阿明为附庸；可汗由莫斯科指定，行政仍由喀山诸伯克掌握）后，穆罕默德·阿明与莫斯科决裂（1505年），劫杀俄商并击败瓦西里三世之军（1506年）。')
    gap(KAZ, 1518, 1521, 'Vasily III installed the Kasimov khan Shah Ali after Muhammad Amin\'s death (1518)',
        '穆罕默德·阿明死后瓦西里三世立卡西莫夫汗沙阿·阿里（1518年）',
        'After a dependency gap (1518–1521: Vasily III installed the Kasimov khan Shah Ali), the Kazan nobility invited Sahib Giray of Crimea (1521) (§3.2: a house invited by the state\'s own nobility). Shah Ali\'s later Muscovite-backed reigns (1546, 1551–1552) lasted under a year. Ends 1552, conquered by Ivan IV.',
        '经依附中断（1518—1521年：瓦西里三世立卡西莫夫汗沙阿·阿里）后，喀山贵族迎立克里米亚的萨希卜·格来（1521年）（§3.2：由本国贵族迎立之家族）。沙阿·阿里此后在莫斯科支持下的两度在位（1546年、1551—1552年）均不足一年。1552年终：为伊凡四世征服。')

# ---- D13 Crimea end ------------------------------------------------------------------------------------------------------
if CRIMEA_END != 1783:
    span(CRI, end=CRIMEA_END)
    trim_end(CRI, CRIMEA_END, 'khans installed and maintained by Russia after 1777 (S54 D13)')

# ---- D14 Astrakhan end ---------------------------------------------------------------------------------------------------
if ASTRAKHAN_END != 1556:
    span(AST, end=ASTRAKHAN_END)
    trim_end(AST, ASTRAKHAN_END, 'Dervish Ali was installed by Ivan IV (1554) (S54 D14)')

# ---- D15 Wallachia and Moldavia ----------------------------------------------------------------------------------------------
WAL_RULERS = [  # 1418–1716, English Wikipedia "List of princes of Wallachia"
    ('Radu II Praznaglava', '拉杜二世·普拉兹纳格拉瓦', 1420, 1422), ('Dan II', '丹二世', 1422, 1426),
    ('Radu II Praznaglava', '拉杜二世·普拉兹纳格拉瓦', 1426, 1427), ('Dan II', '丹二世', 1427, 1431),
    ('Alexandru I Aldea', '亚历山德鲁一世·阿尔代亚', 1431, 1436), ('Vlad II Dracul', '弗拉德二世·德古拉', 1436, 1442),
    ('Mircea II', '米尔恰二世', 1442, 1442), ('Basarab II', '巴萨拉布二世', 1442, 1443),
    ('Vlad II Dracul', '弗拉德二世·德古拉', 1443, 1447), ('Vladislav II', '弗拉迪斯拉夫二世', 1447, 1448),
    ('Vlad III the Impaler', '弗拉德三世（穿刺公）', 1448, 1448), ('Vladislav II', '弗拉迪斯拉夫二世', 1448, 1456),
    ('Vlad III the Impaler', '弗拉德三世（穿刺公）', 1456, 1462), ('Radu III the Fair', '拉杜三世（美男子）', 1462, 1473),
    ('Basarab III Laiotă the Old', '巴萨拉布三世·莱奥塔', 1473, 1473), ('Radu III the Fair', '拉杜三世（美男子）', 1473, 1474),
    ('Basarab III Laiotă the Old', '巴萨拉布三世·莱奥塔', 1474, 1474), ('Radu III the Fair', '拉杜三世（美男子）', 1474, 1475),
    ('Basarab III Laiotă the Old', '巴萨拉布三世·莱奥塔', 1475, 1476), ('Vlad III the Impaler', '弗拉德三世（穿刺公）', 1476, 1477),
    ('Basarab III Laiotă the Old', '巴萨拉布三世·莱奥塔', 1477, 1477),
    ('Basarab IV the Younger', '巴萨拉布四世（小）', 1477, 1481), ('Vlad IV the Monk', '弗拉德四世（修士）', 1481, 1481),
    ('Basarab IV the Younger', '巴萨拉布四世（小）', 1481, 1482), ('Vlad IV the Monk', '弗拉德四世（修士）', 1482, 1495),
    ('Radu IV the Great', '拉杜四世（大）', 1495, 1508), ('Mihnea I the Bad', '米赫内亚一世（恶）', 1508, 1509),
    ('Mircea III the Dragon', '米尔恰三世', 1509, 1510), ('Vlad V the Younger', '弗拉德五世（少）', 1510, 1512),
    ('Neagoe Basarab', '内亚戈埃·巴萨拉布', 1512, 1521), ('Teodosie', '特奥多西耶', 1521, 1521),
    ('Radu V of Afumați', '阿富马齐的拉杜五世', 1521, 1523), ('Vladislav III', '弗拉迪斯拉夫三世', 1523, 1523),
    ('Radu VI Bădica', '拉杜六世·伯迪卡', 1523, 1524), ('Radu V of Afumați', '阿富马齐的拉杜五世', 1524, 1524),
    ('Vladislav III', '弗拉迪斯拉夫三世', 1524, 1524), ('Radu V of Afumați', '阿富马齐的拉杜五世', 1524, 1525),
    ('Vladislav III', '弗拉迪斯拉夫三世', 1525, 1525), ('Radu V of Afumați', '阿富马齐的拉杜五世', 1525, 1529),
    ('Basarab VI', '巴萨拉布六世', 1529, 1529), ('Moise', '莫伊塞', 1529, 1530),
    ('Vlad VI the Drowned', '弗拉德六世（溺亡者）', 1530, 1532), ('Vlad VII Vintilă', '弗拉德七世·温蒂勒', 1532, 1535),
    ('Radu VII Paisie', '拉杜七世·帕伊西耶', 1535, 1545), ('Mircea IV the Shepherd', '米尔恰四世（牧人）', 1545, 1552),
    ('Radu VIII Ilie the Cowherd', '拉杜八世·伊利耶', 1552, 1553), ('Mircea IV the Shepherd', '米尔恰四世（牧人）', 1553, 1554),
    ('Pătrașcu the Good', '珀特拉什库（善良者）', 1554, 1557), ('Mircea IV the Shepherd', '米尔恰四世（牧人）', 1557, 1559),
    ('Petru I the Younger', '彼得鲁一世（少）', 1559, 1568), ('Alexandru II Mircea', '亚历山德鲁二世·米尔恰', 1568, 1577),
    ('Mihnea II the Turk', '米赫内亚二世（土耳其人）', 1577, 1583), ('Petru II Cercel', '彼得鲁二世·切尔切尔', 1583, 1585),
    ('Mihnea II the Turk', '米赫内亚二世（土耳其人）', 1585, 1591), ('Ștefan I Surdul', '斯特凡一世（聋子）', 1591, 1592),
    ('Alexandru III the Bad', '亚历山德鲁三世（恶）', 1592, 1593), ('Michael the Brave', '勇敢的米哈伊', 1593, 1600),
    ('Simion Movilă', '西米昂·莫维勒', 1600, 1601), ('Radu IX Mihnea', '拉杜九世·米赫内亚', 1601, 1602),
    ('Radu X Șerban', '拉杜十世·谢尔班', 1602, 1611), ('Radu IX Mihnea', '拉杜九世·米赫内亚', 1611, 1616),
    ('Gabriel Movilă', '加布里埃尔·莫维勒', 1616, 1616), ('Alexandru IV Iliaș', '亚历山德鲁四世·伊利亚什', 1616, 1618),
    ('Gabriel Movilă', '加布里埃尔·莫维勒', 1618, 1620), ('Radu IX Mihnea', '拉杜九世·米赫内亚', 1620, 1623),
    ('Alexandru V Coconul', '亚历山德鲁五世（孩童）', 1623, 1627), ('Alexandru IV Iliaș', '亚历山德鲁四世·伊利亚什', 1627, 1629),
    ('Leon Tomșa', '莱昂·托姆沙', 1629, 1632), ('Radu XI Iliaș', '拉杜十一世·伊利亚什', 1632, 1632),
    ('Matei Basarab', '马泰·巴萨拉布', 1632, 1654), ('Constantin I Șerban', '康斯坦丁一世·谢尔班', 1654, 1658),
    ('Mihnea III', '米赫内亚三世', 1658, 1659), ('Gheorghe Ghica', '格奥尔基·吉卡', 1659, 1660),
    ('Grigore I Ghica', '格里戈雷一世·吉卡', 1660, 1664), ('Radu Leon', '拉杜·莱昂', 1664, 1669),
    ('Antonie of Popești', '波佩什蒂的安东尼', 1669, 1672), ('Grigore I Ghica', '格里戈雷一世·吉卡', 1672, 1673),
    ('Gheorghe Duca', '格奥尔基·杜卡', 1673, 1678), ('Șerban Cantacuzino', '谢尔班·坎塔库济诺', 1678, 1688),
    ('Constantin Brâncoveanu', '康斯坦丁·布伦科维亚努', 1688, 1714), ('Ștefan Cantacuzino', '斯特凡·坎塔库济诺', 1714, 1716),
]
MOL_RULERS = [  # 1504–1711, English Wikipedia "List of monarchs of Moldavia" (regencies and caretakers not listed, A.3)
    ('Bogdan III the One-Eyed', '独眼博格丹三世', 1504, 1517), ('Stephen IV the Younger', '斯特凡四世（少）', 1517, 1527),
    ('Peter IV Rareș', '彼得四世·拉雷什', 1527, 1538), ('Stephen V Locust', '斯特凡五世（蝗虫）', 1538, 1540),
    ('Alexandru Cornea', '亚历山德鲁·科尔内亚', 1540, 1541), ('Peter IV Rareș', '彼得四世·拉雷什', 1541, 1546),
    ('Ilie II Rareș', '伊利耶二世·拉雷什', 1546, 1551), ('Stephen VI Rareș', '斯特凡六世·拉雷什', 1551, 1552),
    ('Ioan Joldea', '约安·约尔代亚', 1552, 1552), ('Alexandru Lăpușneanu', '亚历山德鲁·勒普什内亚努', 1552, 1561),
    ('Ioan Iacob Heraclid', '约安·雅各布·赫拉克利德', 1561, 1563), ('Ștefan Tomșa', '斯特凡·托姆沙', 1563, 1564),
    ('Alexandru Lăpușneanu', '亚历山德鲁·勒普什内亚努', 1564, 1568), ('Bogdan IV', '博格丹四世', 1568, 1572),
    ('John III the Terrible', '约翰三世（恐怖者）', 1572, 1574), ('Peter V the Lame', '彼得五世（跛子）', 1574, 1577),
    ('Ivan Pidkova', '伊万·皮德科瓦', 1577, 1577), ('Peter V the Lame', '彼得五世（跛子）', 1578, 1579),
    ('John II the Saxon', '约翰二世（撒克逊人）', 1579, 1582), ('Peter V the Lame', '彼得五世（跛子）', 1582, 1591),
    ('Aaron the Tyrant', '暴君阿龙', 1591, 1592), ('Alexandru the Bad', '亚历山德鲁（恶）', 1592, 1592),
    ('Peter VI the Cossack', '哥萨克彼得六世', 1592, 1592), ('Aaron the Tyrant', '暴君阿龙', 1592, 1595),
    ('Ștefan Răzvan', '斯特凡·勒兹万', 1595, 1595), ('Ieremia Movilă', '耶雷米亚·莫维勒', 1595, 1600),
    ('Michael the Brave', '勇敢的米哈伊', 1600, 1600), ('Ieremia Movilă', '耶雷米亚·莫维勒', 1600, 1606),
    ('Simion Movilă', '西米昂·莫维勒', 1606, 1607), ('Mihail Movilă', '米哈伊尔·莫维勒', 1607, 1607),
    ('Constantin Movilă', '康斯坦丁·莫维勒', 1607, 1611), ('Ștefan Tomșa II', '斯特凡·托姆沙二世', 1611, 1615),
    ('Alexandru Movilă', '亚历山德鲁·莫维勒', 1615, 1616), ('Radu Mihnea', '拉杜·米赫内亚', 1616, 1619),
    ('Gaspar Graziani', '加斯帕尔·格拉齐亚尼', 1619, 1620), ('Alexandru Iliaș', '亚历山德鲁·伊利亚什', 1620, 1621),
    ('Ștefan Tomșa II', '斯特凡·托姆沙二世', 1621, 1623), ('Radu Mihnea', '拉杜·米赫内亚', 1623, 1626),
    ('Miron Barnovschi-Movilă', '米龙·巴尔诺夫斯基-莫维勒', 1626, 1629), ('Alexandru the Child', '亚历山德鲁（孩童）', 1629, 1630),
    ('Moise Movilă', '莫伊塞·莫维勒', 1630, 1631), ('Alexandru Iliaș', '亚历山德鲁·伊利亚什', 1631, 1633),
    ('Miron Barnovschi-Movilă', '米龙·巴尔诺夫斯基-莫维勒', 1633, 1633), ('Moise Movilă', '莫伊塞·莫维勒', 1633, 1634),
    ('Vasile Lupu', '瓦西里·卢普', 1634, 1653), ('Gheorghe Ștefan', '格奥尔基·斯特凡', 1653, 1658),
    ('Gheorghe Ghica', '格奥尔基·吉卡', 1658, 1659), ('Constantin Șerban', '康斯坦丁·谢尔班', 1659, 1659),
    ('Ștefăniță Lupu', '斯特凡尼策·卢普', 1659, 1661), ('Constantin Șerban', '康斯坦丁·谢尔班', 1661, 1661),
    ('Ștefăniță Lupu', '斯特凡尼策·卢普', 1661, 1661), ('Eustratie Dabija', '欧斯特拉蒂耶·达比亚', 1661, 1665),
    ('Gheorghe Duca', '格奥尔基·杜卡', 1665, 1666), ('Iliaș Alexandru', '伊利亚什·亚历山德鲁', 1666, 1668),
    ('Gheorghe Duca', '格奥尔基·杜卡', 1668, 1672), ('Ștefan Petriceicu', '斯特凡·佩特里切伊库', 1672, 1673),
    ('Dumitrașcu Cantacuzino', '杜米特拉什库·坎塔库济诺', 1673, 1673), ('Ștefan Petriceicu', '斯特凡·佩特里切伊库', 1673, 1674),
    ('Dumitrașcu Cantacuzino', '杜米特拉什库·坎塔库济诺', 1674, 1675), ('Antonie Ruset', '安东尼·鲁塞特', 1675, 1678),
    ('Gheorghe Duca', '格奥尔基·杜卡', 1678, 1683), ('Ștefan Petriceicu', '斯特凡·佩特里切伊库', 1683, 1684),
    ('Dumitrașcu Cantacuzino', '杜米特拉什库·坎塔库济诺', 1684, 1685), ('Constantin Cantemir', '康斯坦丁·坎特米尔', 1685, 1693),
    ('Dimitrie Cantemir', '迪米特里·坎特米尔', 1693, 1693), ('Constantin Duca', '康斯坦丁·杜卡', 1693, 1695),
    ('Antioh Cantemir', '安蒂奥赫·坎特米尔', 1695, 1700), ('Constantin Duca', '康斯坦丁·杜卡', 1700, 1703),
    ('Mihai Racoviță', '米哈伊·拉科维策', 1703, 1705), ('Antioh Cantemir', '安蒂奥赫·坎特米尔', 1705, 1707),
    ('Mihai Racoviță', '米哈伊·拉科维策', 1707, 1709), ('Nicholas Mavrocordatos', '尼古拉·马夫罗科达托斯', 1709, 1710),
    ('Dimitrie Cantemir', '迪米特里·坎特米尔', 1710, 1711),
]
if DANUBIAN:
    span(WAL, end=1716)
    d.set_ruler(rid(WAL, 'Mircea the Elder', 1397), end=1418, source=W, reason='Mircea died 31 January 1418 (S54 D15)')
    d.set_ruler(rid(WAL, 'Michael I', 1415), start=1418, end=1420, source=W, reason='sole reign 1418–1420 (S54 D15)',
                note_en='Co-ruler with his father Mircea from 1415', note_zh='1415年起与其父米尔恰共治')
    for en, zh, a, b in WAL_RULERS:
        ruler(WAL, en, zh, a, b, 'title.voivode_dagong', why='reign added: span extended to 1716 (S12, S54 D15)')
    d.set_ruler(rid(WAL, 'Michael the Brave', 1593), source=W, reason='note (S54 D15)',
                note_en='Also ruled Transylvania (1599–1600) and Moldavia (May–September 1600); the joint rule lasted under a year and is not recorded as a union',
                note_zh='亦统治特兰西瓦尼亚（1599—1600年）与摩尔达维亚（1600年5—9月）；共主不足一年，未作共主邦联记录')
    phase_named(WAL, 1387, 'Mircea the Elder and Ottoman Pressure', '老米尔恰与奥斯曼压力')
    add_phase_at(WAL, 1418, 'Ottoman Suzerainty and Dynastic Contest', '奥斯曼宗主权与王族争位', 'Drăculești–Dănești rivalry')
    add_phase_at(WAL, 1593, 'Michael the Brave', '勇敢的米哈伊', 'war of independence 1594–1601')
    add_phase_at(WAL, 1602, 'Boyar Princes to Brâncoveanu', '贵族诸公至布伦科维亚努', 'elected boyar princes under Ottoman suzerainty')
    span(MOL, end=1711)
    d.set_ruler(rid(MOL, 'Stephen III', 1457), end=1504, source=W, reason='reigned until his death in July 1504 (S54 D15)')
    for en, zh, a, b in MOL_RULERS:
        ruler(MOL, en, zh, a, b, 'title.voivode', why='reign added: span extended to 1711 (S12, S54 D15)')
    add_phase_at(MOL, 1505, 'Ottoman Suzerainty and Contested Thrones', '奥斯曼宗主权与王位纷争', 'after Stephen the Great')
    add_phase_at(MOL, 1634, 'Vasile Lupu to Cantemir', '瓦西里·卢普至坎特米尔', 'Vasile Lupu')

# ---- D16 Rus unions ------------------------------------------------------------------------------------------------------
if RUS_UNIONS == 'record':
    d.add_union('Tver–Vladimir', '特维尔—弗拉基米尔', [(TVE, 1304, 1318), (VSU, 1304, 1318)], source=W,
                note_en='Mikhail of Tver held the grand-princely throne of Vladimir by the khan\'s patent',
                note_zh='特维尔的米哈伊尔凭可汗敕书据有弗拉基米尔大公之位')
    d.add_union('Tver–Vladimir', '特维尔—弗拉基米尔', [(TVE, 1322, 1327), (VSU, 1322, 1327)], source=W,
                note_en='Dmitry and Alexander of Tver as grand princes of Vladimir', note_zh='特维尔的德米特里与亚历山大为弗拉基米尔大公')
    d.add_union('Moscow–Vladimir', '莫斯科—弗拉基米尔', [(MOS, 1318, 1322), (VSU, 1318, 1322)], source=W,
                note_en='Yury of Moscow as grand prince of Vladimir', note_zh='莫斯科的尤里为弗拉基米尔大公')

# ---- D1 notes, precision, names --------------------------------------------------------------------------------------------
NOTE = {
    OGB: ('Onogur-Bulgar realm of Kubrat north of the Black Sea (c. 632), known from Byzantine chroniclers (Nikephoros, Theophanes). Ends c. 668: overrun by the Khazars under Batbayan; Kubrat\'s sons led their followers to the Danube (First Bulgarian Empire) and the Volga.',
          '库布拉特在黑海以北建立的乌诺古尔—保加尔国家（约632年），见于拜占庭编年史家（尼基弗鲁斯、狄奥法内斯）。约668年终：巴特巴扬时为可萨人所灭；库布拉特诸子率部迁往多瑙河（第一保加利亚帝国）与伏尔加河。'),
    KHZ: ('Khazar khaganate from its break with the Western Turkic Khaganate (c. 650), with a dual kingship of khagan and bek; the ruling elite converted to Judaism (c. 740–800). Ends 969: Sviatoslav I of Kiev destroyed Sarkel and Atil (965–969).',
          '可萨汗国，自脱离西突厥汗国（约650年）起，实行可汗与伯克双王制；统治集团改宗犹太教（约740—800年）。969年终：基辅斯维亚托斯拉夫一世摧毁萨克尔与阿的尔（965—969年）。'),
    KR: ('Rus\' state from Oleg\'s capture of Kiev (882, Primary Chronicle date). Ends 1132 at the death of Mstislav I: the disintegration of Kievan Rus\', after which the principalities were de facto independent (S54 D2, as Francia 843). Succeeded in Kiev by the Principality of Kiev.',
         '罗斯国家，自奥列格攻取基辅起（882年，《往年纪事》纪年）。1132年终：姆斯季斯拉夫一世卒，基辅罗斯解体，诸公国事实上独立（S54 D2，同法兰克843年）。基辅由基辅公国继承。'),
    KIE: ('Inner principality of Kiev from the death of Mstislav I (1132): the Kievan throne, contested by the Monomakhovichi, Olgovichi and Rostislavichi, after Kievan Rus\' broke up. Ends 1240: Batu Khan destroyed Kiev. Nominally continued under governors of Vladimir\'s princes, Galicia-Volhynia and Lithuania until 1471 (Kiev Voivodeship).',
          '基辅内公国，自姆斯季斯拉夫一世卒（1132年）起：基辅罗斯解体后，基辅王位为莫诺马赫系、奥列格系与罗斯季斯拉夫系所争。1240年终：拔都毁基辅。名义上在弗拉基米尔诸公、加利西亚—沃伦与立陶宛治下延续至1471年（改为基辅省）。'),
    CHE: ('Principality of Chernigov from the Council of Liubech (1097), which gave it to Sviatoslav\'s sons as their patrimony. Nominal start: 1024 (Mstislav of Tmutarakan; held by Yaroslav\'s line by appointment 1054–1097). Vassal of the Golden Horde from 1245; seat moved to Bryansk after 1246 (later rulers not listed). Ends 1362: Algirdas of Lithuania installed his son Dmitry Korybut (V1). Nominally continued as a Lithuanian principality until 1402.',
          '切尔尼戈夫公国，自柳别奇会议（1097年）以其地为斯维亚托斯拉夫诸子世袭领地起。名义起始：1024年（特穆塔拉坎的姆斯季斯拉夫；1054—1097年由雅罗斯拉夫一系分封领有）。1245年起为金帐汗国藩属；1246年后治所迁往布良斯克（其后统治者未列）。1362年终：立陶宛阿尔吉尔达斯立其子德米特里·科里布特（V1）。名义上作为立陶宛属公国延续至1402年。'),
    VOL: ('Principality of Volhynia (Volodymyr) from 1154, when it became the patrimony of Izyaslav II\'s line (Lutsk separated). Nominal start: 987 (Vsevolod, son of Vladimir I; assigned by Kiev until 1154). Ends 1199: Roman the Great united it with Galicia.',
          '沃伦（弗拉基米尔）公国，自1154年成为伊贾斯拉夫二世一系世袭领地起（卢茨克分出）。名义起始：987年（弗拉基米尔一世之子弗谢沃洛德；1154年前由基辅分封）。1199年终：大罗曼将其与加利西亚合并。'),
    SMO: ('Principality of Smolensk from 1125, when Rostislav Mstislavich, founder of the Rostislavichi, received it; his line held it to the end. Nominal start: 1054 (Vyacheslav Yaroslavich; princes assigned by Kiev until 1125). Vassal of the Golden Horde from 1274.',
          '斯摩棱斯克公国，自1125年罗斯季斯拉夫系始祖罗斯季斯拉夫·姆斯季斯拉维奇受封起；其后裔世守至终。名义起始：1054年（维亚切斯拉夫·雅罗斯拉维奇；1125年前诸王公由基辅分封）。1274年起为金帐汗国藩属。'),
    GAL: ('Principality of Galicia (Halych) of the Rostislavichi, formed 1124–1141 by Vladimirko Volodarovich\'s union of Zvenyhorod, Peremyshl and Terebovl. A Hungarian occupation (1188–1189) lasted about a year. Ends 1199: Roman the Great of Volhynia took Halych.',
          '罗斯季斯拉夫系的加利西亚（哈利奇）公国，1124—1141年由弗拉基米尔科·沃洛达列维奇合并兹韦尼戈罗德、佩列梅什尔与捷列博夫利而成。匈牙利占领（1188—1189年）约一年。1199年终：沃伦大罗曼取哈利奇。'),
    VSU: ('Principality of Suzdal from 1125, when Yury Dolgoruky made it a virtually independent seat; Grand Principality of Vladimir from 1157 (Andrey Bogolyubsky). Vassal of the Golden Horde from 1238/1243; the khans granted the grand-princely title among the Vsevolodovichi. Ends 1331: from Ivan Kalita the title and domain were held by the princes of Moscow (Nizhny Novgorod 1360–1363), with no government of its own. Nominally continued until 1389, when Dmitry Donskoy bequeathed it to his son as patrimony.',
          '苏兹达尔公国，自1125年尤里·多尔戈鲁基使之成为事实上独立的王座起；1157年起为弗拉基米尔大公国（安德烈·博戈柳布斯基）。1238/1243年起为金帐汗国藩属，可汗在弗谢沃洛德诸系之间授予大公称号。1331年终：自伊凡·卡利塔起，该称号与领地由莫斯科诸公据有（1360—1363年为下诺夫哥罗德），已无自身政府。名义上延续至1389年，德米特里·顿斯科伊将其作为世袭领地传子。'),
    RYA: ('Principality of Ryazan from its separation from Murom (1129) under the Sviatoslavichi.',
          '梁赞公国，自1129年在斯维亚托斯拉夫系下从穆罗姆分出起。'),
    NOV: ('Novgorod Republic from the revolt of 1136, when the veche expelled Prince Vsevolod Mstislavich and began to choose its princes; the princes listed were invited, while the posadnik and the archbishop governed. Ends 1478: annexed by Ivan III of Moscow.',
          '诺夫哥罗德共和国，自1136年起义：市民大会驱逐弗谢沃洛德·姆斯季斯拉维奇，此后自择王公；所列王公为受邀者，实际由市长（波萨德尼克）与大主教治理。1478年终：为莫斯科伊凡三世吞并。'),
    GV: ('Principality of Galicia-Volhynia from Roman the Great\'s union of the two principalities (1199); kingdom from Daniel\'s coronation (1253, v1.19: title only). Vassal of the Golden Horde from 1246. Hungarian and Polish occupations of Halych (1205–1238) did not interrupt it, since the house held Volhynia. The 1323–1325 interregnum was ruled by the boyars until Bolesław-Yury II was invited (§3.2). Ends 1349: Casimir III of Poland took Halych; Volhynia passed to Lubart of Lithuania.',
         '加利西亚—沃伦公国，自大罗曼合并两公国（1199年）起；丹尼尔加冕（1253年）后为王国（v1.19：仅改称号）。1246年起为金帐汗国藩属。匈牙利与波兰占领哈利奇（1205—1238年）未致中断，因王室据有沃伦。1323—1325年空位期由贵族治理，后迎立博莱斯瓦夫—尤里二世（§3.2）。1349年终：波兰卡齐米日三世取哈利奇；沃伦归立陶宛的柳巴尔塔斯。'),
    GH: ('Golden Horde (ulus of Jochi) from 1260, when the khanates became independent after Möngke\'s death, as the Chagatai Khanate and the Ilkhanate (S54 D9). Nominal start: 1242 (Batu\'s return and the founding of Sarai; the ulus of Jochi from 1225, within the Mongol Empire). Ends 1502: the Crimean khan Meñli Giray sacked Sarai; the Great Horde dissolved.',
          '金帐汗国（术赤兀鲁思），自1260年蒙哥死后诸汗国独立起，同察合台汗国与伊儿汗国（S54 D9）。名义起始：1242年（拔都西归，建萨莱；1225年起术赤兀鲁思属蒙古帝国）。1502年终：克里米亚汗明里·格来攻破萨莱，大帐汗国解体。'),
    LIT: ('Grand Duchy of Lithuania from Mindaugas\'s unification of the Lithuanian lands (c. 1236); kingdom 1253–1263 (v1.19: title only). In personal union with Poland from 1386. Ends 1569: Union of Lublin, merged into the Polish–Lithuanian Commonwealth.',
          '立陶宛大公国，自明道加斯统一立陶宛诸地（约1236年）起；1253—1263年为王国（v1.19：仅改称号）。1386年起与波兰为共主邦联。1569年终：卢布林联合，并入波兰—立陶宛联邦。'),
    TVE: ('Principality of Tver from 1247, when Yaroslav Yaroslavich received it; grand principality and rival of Moscow for the throne of Vladimir (1304–1327). Ends 1485: annexed by Ivan III of Moscow.',
          '特维尔公国，自1247年雅罗斯拉夫·雅罗斯拉维奇受封起；为大公国，与莫斯科争夺弗拉基米尔大公之位（1304—1327年）。1485年终：为莫斯科伊凡三世吞并。'),
    MOS: ('Principality of Moscow from 1263, when Daniel, Alexander Nevsky\'s youngest son, received it (governed by his uncle\'s lieutenants until 1271; Daniel first attested 1282); grand princes of Vladimir from 1331, grand principality from 1389. Vassal of the Golden Horde until 1480. Tsardom from Ivan IV\'s coronation (1547) and empire from Peter I\'s imperial title (1721), changes of title only (v1.19, S54 D10–D11). The Time of Troubles (1610–1613) is not a gap: the Council of All the Land and the national militia governed in the name of the state while the Poles held Moscow.',
          '莫斯科公国，自1263年亚历山大·涅夫斯基幼子丹尼尔受封起（1271年前由其叔父之代理人治理；丹尼尔首见于1282年）；1331年起兼弗拉基米尔大公，1389年起为大公国。至1480年为金帐汗国藩属。伊凡四世加冕（1547年）称沙皇国，彼得一世称帝（1721年）称帝国，均仅改称号（v1.19，S54 D10—D11）。动乱时期（1610—1613年）不作中断：波兰人据莫斯科时，全国缙绅会议与国民军以国家名义治理。'),
    NNS: ('Grand Principality of Nizhny Novgorod-Suzdal from 1341, when the khan granted Nizhny Novgorod and Gorodets to Konstantin of Suzdal. Ends 1392: Vasily I of Moscow bought the khan\'s patent and the boyars opened the city. Nominally continued: the Suzdal princes resisted until about 1418.',
          '下诺夫哥罗德—苏兹达尔大公国，自1341年可汗将下诺夫哥罗德与戈罗杰茨授予苏兹达尔的康斯坦丁起。1392年终：莫斯科瓦西里一世向可汗购得敕书，贵族开城。名义延续：苏兹达尔诸公抵抗至约1418年。'),
    PSK: ('Pskov Republic from the Treaty of Bolotovo (1348), by which Novgorod renounced appointing Pskov\'s posadniks (some historians date the treaty 1329–1342). Governed by the veche and elected posadniks; no rulers listed (A.3). Princes appointed by Moscow from 1399 commanded its army, but Pskov kept its own administration and diplomacy. Ends 1510: Vasily III declared Pskov his patrimony and dissolved the veche.',
          '普斯科夫共和国，自博洛托沃条约（1348年）起：诺夫哥罗德放弃任命普斯科夫市长之权（部分史家定该条约于1329—1342年）。由市民大会与民选市长治理；不列统治者（A.3）。1399年起由莫斯科任命之王公统军，但普斯科夫保有自身行政与外交。1510年终：瓦西里三世宣布普斯科夫为其世袭领地，解散市民大会。'),
    KAZ: ('Khanate of Kazan from Ulugh Muhammad\'s seizure of Kazan (1438).',
          '喀山汗国，自乌鲁格·穆罕默德占据喀山（1438年）起。'),
    CRI: ('Crimean Khanate from Hacı I Giray\'s independence from the Golden Horde (1441). Ottoman vassal from 1475; the sultans confirmed and replaced khans from the Giray house (investiture, S12). Independent under the Treaty of Küçük Kaynarca (1774). Ends 1777: Russian troops installed and kept Şahin Giray (I2/V1). Nominally continued until the Russian annexation (1783).',
          '克里米亚汗国，自哈吉一世·格来脱离金帐汗国独立（1441年）起。1475年起为奥斯曼藩属；苏丹在格来家族中册立与更换可汗（视为册封，S12）。依库楚克开纳吉和约（1774年）独立。1777年终：俄军扶立并维持沙欣·格来（I2/V1）。名义上延续至俄国吞并（1783年）。'),
    AST: ('Khanate of Astrakhan from its separation from the Great Horde (1466). Ends 1554: Ivan IV took Astrakhan and installed Dervish Ali as his client (V1). Nominally continued until the annexation (1556).',
          '阿斯特拉罕汗国，自脱离大帐汗国（1466年）起。1554年终：伊凡四世攻取阿斯特拉罕，立德尔维什·阿里为附庸（V1）。名义上延续至吞并（1556年）。'),
    NOG: ('Nogai Horde of the Manghit beys, descendants of Edigu, from c. 1480 (first bey listed: Abbas; Wikipedia dates its separation from the Golden Horde to the 1440s). Its beys were Muscovite allies from 1557. Ends 1634: the Kalmyks drove the Great Nogai Horde from the Volga steppe.',
          '诺盖汗国，由也迪古后裔曼吉特部伯克统治，约1480年起（所列首位伯克：阿巴斯；维基百科定其脱离金帐汗国于15世纪40年代）。1557年起其伯克为莫斯科盟友。1634年终：卡尔梅克人将大诺盖帐逐出伏尔加草原。'),
    WAL: ('Principality of Wallachia, from Basarab I\'s victory over Charles I of Hungary at Posada (1330), which ended Hungarian overlordship. Tributary to the Ottomans from 1417; princes were elected by the boyars from the Basarab branches (Drăculești, Dănești) and later from boyar families, and confirmed by the Porte; Wallachia kept its own army, revenue and diplomacy (I5, S12). Ends 1716: the Porte appointed Nicholas Mavrocordatos, the first Phanariot prince (V1). Nominally continued until the union with Moldavia (1859/1862).',
          '瓦拉几亚公国，自巴萨拉布一世在波萨达战胜匈牙利查理一世（1330年）、结束匈牙利宗主权起。1417年起向奥斯曼纳贡；君主由贵族从巴萨拉布诸支（德古拉系、丹系）及后来的贵族家族中推选，经奥斯曼确认；保有自身军队、财政与外交（I5，S12）。1716年终：奥斯曼直接任命首位法纳尔人君主尼古拉·马夫罗科达托斯（V1）。名义上延续至与摩尔达维亚合并（1859/1862年）。'),
    MOL: ('Principality of Moldavia, from Bogdan I\'s crossing of the Carpathians and revolt against Hungary (1359), which made it independent. Tributary to the Ottomans from 1456 and a vassal from 1538; princes were elected by the boyars and confirmed by the Porte (I5, S12). Ends 1711: after Dimitrie Cantemir sided with Peter I, the Porte appointed Nicholas Mavrocordatos and the Phanariot regime began (V1). Nominally continued until the union with Wallachia (1859/1862).',
          '摩尔达维亚公国，自博格丹一世越过喀尔巴阡山、反抗匈牙利而独立（1359年）起。1456年起向奥斯曼纳贡，1538年起为藩属；君主由贵族推选，经奥斯曼确认（I5，S12）。1711年终：迪米特里·坎特米尔投向彼得一世后，奥斯曼任命尼古拉·马夫罗科达托斯，法纳尔政权开始（V1）。名义上延续至与瓦拉几亚合并（1859/1862年）。'),
}
POL1 = ('Principality of Polotsk under Rogvolod, a non-Rurikid prince (c. 945–978; Primary Chronicle).',
        '罗格沃洛德（非留里克系王公）治下的波洛茨克公国（约945—978年；《往年纪事》）。')

if NOTES:
    for pid, (en, zh) in NOTE.items():
        if pid not in alive():
            continue
        d.set_span(pid, 1, note_en=en, note_zh=zh, source=W)
    if APPANAGE:
        span(POL, 1, note_en=POL1[0], note_zh=POL1[1])
    else:
        span(POL, 1, note_en='Principality of Polotsk from Rogvolod (c. 945). Annexed by the Grand Duchy of Lithuania 1307.',
             note_zh='波洛茨克公国，自罗格沃洛德（约945年）起。1307年并入立陶宛大公国。')
    span(OGB, start_precision='circa', end_precision='circa')
    span(KHZ, start_precision='circa')
    span(KR, certainty='probable')
    span(LIT, start_precision='circa')
    span(NOG, start_precision='circa', certainty='disputed')
    if PEREYASLAVL != 'remove':
        span(PER, note_en='Principality of Pereyaslavl from the disintegration of Kievan Rus\' (1132). Ends 1239: destroyed by the Mongols.',
             note_zh='佩列亚斯拉夫公国，自基辅罗斯解体（1132年）起。1239年终：为蒙古所毁。')
    for pid in B1:
        if pid in alive():
            for s in d.spans(pid):
                if not s['source']:
                    s['source'] = W; d._touch('spans')
    # rulers: titles and notes
    d.set_ruler(rid(GV, 'Daniel of Galicia', 1253), title_id='title.king', source=W, reason='crowned King of Ruthenia 1253')
    # names
    nm(KR, 'official', "Rus' Land", '罗斯国土', note_en='Rusĭskaya zemlya', note_zh='Rusĭskaya zemlya')
    nm(VSU, 'official', 'Principality of Suzdal', '苏兹达尔公国', 1125, 1157)
    nm(VSU, 'official', 'Grand Principality of Vladimir', '弗拉基米尔大公国', 1157, VLADIMIR_END)
    nm(GV, 'official', 'Principality of Galicia-Volhynia', '加利西亚—沃伦公国', 1199, 1253)
    nm(GV, 'official', 'Kingdom of Ruthenia', '罗塞尼亚王国', 1253, 1349)
    nm(LIT, 'official', 'Kingdom of Lithuania', '立陶宛王国', 1253, 1263)
    nm(GH, 'historiographic', 'Ulus of Jochi', '术赤兀鲁思')
    nm(GH, 'historiographic', 'Great Horde', '大帐汗国', 1466, 1502)
    nm(NOV, 'official', 'Lord Novgorod the Great', '大诺夫哥罗德君主', note_en='Gospodin Veliky Novgorod', note_zh='Gospodin Veliky Novgorod')
    nm(NNS, 'official', 'Grand Principality of Nizhny Novgorod-Suzdal', '下诺夫哥罗德—苏兹达尔大公国')
    nm(GAL, 'conventional', 'Principality of Halych', '哈利奇公国')
    nm(VOL, 'conventional', 'Principality of Volodymyr', '弗拉基米尔—沃伦公国')
    if RUS == MOS:
        nm(MOS, 'official', 'Principality of Moscow', '莫斯科公国', 1263, 1389)
        nm(MOS, 'official', 'Grand Principality of Moscow', '莫斯科大公国', 1389, 1547)
        nm(MOS, 'historiographic', 'Muscovy', '莫斯科维')
        if RUSSIA_1547 == 'merge':
            nm(MOS, 'official', 'Tsardom of Russia', '俄罗斯沙皇国', 1547, 1721)
        if RUSSIA_1721 == 'merge':
            nm(MOS, 'official', 'Russian Empire', '俄罗斯帝国', 1721, 1917)

# ---- D17 relations -------------------------------------------------------------------------------------------------------
def rel(a, b, t, s='', en='', zh='', e=''):
    if a in alive() and b in alive():
        d.add_relation(a, b, t, start=s, end=e, source=W, note_en=en, note_zh=zh)


def rus_at(y):
    """The Muscovite/Russian polity alive in year y under the D10/D11 choices."""
    if y < 1547 or RUSSIA_1547 == 'merge':
        return MOS if (y < 1721 or RUSSIA_1721 == 'merge') else RUE
    return TSA if (y < 1721 or RUSSIA_1721 == 'merge') else RUE


if RELATIONS:
    if KIEV == 'split':
        rel(KR, KIE, 'succeeded_by', 1132, 'disintegration of Kievan Rus\'', '基辅罗斯解体')
        rel(NOV, KIE, 'split_from', 1136, 'the veche expelled the prince appointed from Kiev', '市民大会驱逐基辅所派王公')
    else:
        rel(NOV, KR, 'split_from', 1136)
    for pid, y in ((CHE, 1097), (SMO, 1125), (GAL, 1124), (VSU, 1125), (VOL, 1154 if APPANAGE else 987)):
        rel(pid, KR, 'split_from', y if (KIEV == 'merge' or y <= 1132) else '')
    rel(RYA, CHE, 'split_from', 1129, 'Murom-Ryazan under the Sviatoslavichi', '斯维亚托斯拉夫系的穆罗姆—梁赞')
    rel(GAL, GV, 'merged_into', 1199); rel(VOL, GV, 'succeeded_by', 1199, 'Roman the Great united Volhynia and Galicia', '大罗曼合并沃伦与加利西亚')
    rel(MOS, VSU, 'split_from', 1263); rel(TVE, VSU, 'split_from', 1247)
    rel(VSU, MOS, 'merged_into', VLADIMIR_END, 'grand-princely title held by Moscow\'s princes', '大公称号归莫斯科诸公')
    for pid, y in ((TVE, 1485), (NOV, 1478), (PSK, 1510), (RYA, 1521), (NNS, 1392), (KAZ, 1552)):
        rel(pid, rus_at(y), 'merged_into', y)
    rel(AST, rus_at(ASTRAKHAN_END), 'merged_into', ASTRAKHAN_END)
    rel(PSK, NOV, 'split_from', 1348, 'Treaty of Bolotovo', '博洛托沃条约')
    for pid, y in ((SMO, 1404), (POL, 1307), (CHE, CHERNIGOV_END)):
        rel(pid, LIT, 'merged_into', y)
    rel(GH, MONG, 'split_from', HORDE_START if HORDE_START <= 1260 else '')
    for pid, y in ((KAZ, 1438), (CRI, 1441), (AST, 1466), (NOG, '')):
        rel(pid, GH, 'split_from', y)
    rel(CRI, OTT, 'vassal_of', 1475, 'Ottoman suzerainty until the Treaty of Küçük Kaynarca', '奥斯曼宗主权至库楚克开纳吉和约', 1774)
    rel(CRI, rus_at(CRIMEA_END), 'merged_into', CRIMEA_END,
        'Russian protectorate, annexed 1783', '俄国保护国，1783年被吞并')
    rel(WAL, OTT, 'vassal_of', 1417, 'tributary, princes confirmed by the Porte', '纳贡，君主经奥斯曼确认', 1716)
    rel(MOL, OTT, 'vassal_of', 1456, 'tributary from 1456, vassal from 1538', '1456年起纳贡，1538年起为藩属', 1711)
    for pid, a, b in ((VSU, HORDE_START, VLADIMIR_END), (MOS, 1263, 1480), (TVE, HORDE_START, 1480), (RYA, HORDE_START, 1480),
                      (NNS, 1341, 1392), (GV, HORDE_START, 1349), (NOV, HORDE_START, 1478), (CHE, HORDE_START, CHERNIGOV_END)):
        rel(pid, GH, 'vassal_of', max(a, HORDE_START), 'tribute and the khan\'s patent (yarlyk)', '纳贡与可汗敕书（札儿里黑）', b)
    rel(OGB, BUL1, 'succeeded_by', '', 'Asparukh\'s Bulgars on the Danube (681)', '阿斯帕鲁赫的保加尔人移居多瑙河（681年）')


def fit_ranges(pid, why):
    """Dated attribute and name rows of a polity are clipped to its spans and split around its gaps (V10)."""
    sp = [(int(s['start']), d._end(s['end']), s['end']) for s in d.spans(pid)]
    for tname in ('polity_attributes', 'polity_names'):
        for r in [r for r in d.t[tname] if r['polity_id'] == pid and r['start']]:
            a, b = int(r['start']), d._end(r['end'])
            parts = [(max(a, s), min(b, e), raw if b >= e else str(min(b, e))) for s, e, raw in sp if a <= e and b >= s]
            if [(x, y) for x, y, _ in parts] == [(a, b)]:
                continue
            d._note('set_range', f'{tname};{pid}', f'{r["name_en"] if tname == "polity_names" else r["attribute"] + " " + r["value_id"]} '
                    f'{a}–{r["end"] or "present"} -> ' + ', '.join(f'{x}–{z or "present"}' for x, _, z in parts) + f'. {why}', W)
            if not parts:
                d.t[tname].remove(r)
            else:
                r['start'], r['end'] = str(parts[0][0]), parts[0][2]
                for x, _, z in parts[1:]:
                    extra = {'is_primary': 'false'} if tname == 'polity_attributes' else {}
                    d.t[tname].append({**r, 'start': str(x), 'end': z, **extra})
            d._touch(tname)


for pid in [p for p in B1 if p in alive()]:
    fit_ranges(pid, 'ranges follow the spans after S54')

d.save()
print('S54 done; polities:', len(d.t['polities']), 'unions:', len(d.t['unions']), 'lineages:', len(d.t['lineages']))
