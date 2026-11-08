"""S43 — Stage 2.10, regional pass G07 South Europe, batch B1: polities starting before 1000 (37).

Ancient Greece, Rome and the Balkan kingdoms; the Roman Empire, its western and eastern successors and the Germanic
kingdoms; Lombard and Byzantine Italy (Spoleto, Benevento, Capua, Salerno, Naples, Venice, the Papal States); Iberia to
the Caliphate of Córdoba; early Serbia, Croatia, Zahumlje and the First Bulgarian Empire. Spans checked against English
Wikipedia. Rules: S34 case note (legendary starts), I1, I2, I5 (member states), R1, R2 (external takeovers), R3, §3.2,
§3.3/§3.3a (gaps, S28 descent), v1.7 (renaming and title changes).
Decisions are switches below (see notes/sessions/2026-11-06-S43-G07-B1.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S43_G07_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S43) -----------------------------------------------------------------------------------------
NOTES = True            # D1: source and note on every B1 span; names; ruler fixes (Athens, Roman consuls, Salerno 849)
TRAD = 'documented'     # D2: legendary starts (S34 case note). 'documented' = Athens from the first annual archon (683 BCE),
                        #     Venice from Orso Ipato (726), legendary rulers removed; 'traditional' = keep 1068 BCE / 697,
                        #     marked circa and disputed. Either way: Roman Kingdom tier B, circa starts for Sparta, Macedonia
BYZ = 395               # D3: Byzantine Empire from the division of 395 (no overlap with the Roman Empire 330–395);
                        #     'merge' = the Roman Empire continues in the East to 1453 (one polity, Western split off 395)
NICAEA = 'fold'         # D4: 'fold' = Nicaea is the Byzantine Empire in exile 1204–1261 (capital lost, territory held,
                        #     §3.3a; ruler list already counts the Laskarids); 'r3' = Byzantine Empire ends 1204 and the
                        #     Nicaean empire continues to 1453 after recovering Constantinople (R3, as Southern Song)
ODRYSIAN_END = -341     # D5: Odrysian kingdom ends with Philip II's conquest (342–341 BCE); Seuthes III's revival has
                        #     uncertain descent (S28). -30 = keep to c. 30 BCE (enwiki infobox)
ILLYRIA = 'ardiaei'     # D6: 'ardiaei' = the Ardiaean kingdom c. 260–168 BCE (Bardylis's kingdom c. 400–358 is another
                        #     polity, S28); 'keep' = c. 400–168 BCE. Both end 168 BCE (Gentius captured, I2)
DACIA_START = -82       # D7: -82 = Burebista's unification (enwiki: kingdom formed 82 BCE); -168 = enwiki infobox
TITLES = True           # D8: title elevations by the same regime are not new polities (v1.7): Emirate + Caliphate of
                        #     Córdoba (929), Duchy + Kingdom of Croatia (925). False = keep separate
CRO_END = 1097          # D9: Croatia ends with Petar Snačić's death at Gvozd (1097); 1102 = Coloman's coronation
SPOLETO_END = 742       # D10: Spoleto ends when Liutprand installed his nephew (742; thereafter royal appointees, I5 V1);
                        #      776 = keep (Hildeprand submits to Charlemagne)
BENEVENTO = 'strict'    # D11: 'strict' = Duchy + Principality one polity (v1.7), gap 891–897, ends 900 (Capuan conquest,
                        #      R2), Landulfid principality 981–1077 a new polity (gap 1050–1054); 'light' = one polity
                        #      577–1077 with gaps 891–897 and 1050–1054, Capuan union 900–981 a phase
CAPUA_SPLIT = True      # D12: Capua split at the Norman conquest (1058, R2 external); False = one polity 861–1139.
                        #      Either way: gap 1135–1137 (Roger II's son Alfonso as prince)
NAPLES_START = 840      # D13: 840 = Sergius I elected, hereditary dukes, de facto independent (I5 V1); 661 = keep.
                        #      Either way: gap 1027–1029 (Pandulf IV of Capua held Naples)
BARCELONA_START = 878   # D14: 878 = Wilfred the Hairy, founder of the hereditary line (Tahirid/Samanid precedent);
                        #      801 = Frankish conquest (appointed counts); 988 = Borrell II's break with the Capetians
ASTURIAS = 'merge'      # D15: 'merge' = Asturias + León one polity 718–1230 (capital move and division within the house,
                        #      §3.2); 'keep' = two polities (overlap 910–924 stays)
GAPS = True             # D16: Papal States gaps 1798–1800 and 1809–1814; Serbia gap 924–927 and end c. 960
ZACHLUMIA = 'michael'   # D17: 'michael' = Zahumlje c. 910–935 (Michael Višević); Ljutovid c. 1039–1054 → Stage 7;
                        #      'keep' = 910–1054 as now
RELATIONS = True        # D18: succession and split links, lineage "Ancient Rome"

d = Data('.', session='S43')
W = 'enwiki'
DIS = 'disputed'
C = 'circa'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


def fold(keep, others, why_en, why_zh):
    for a in others:
        d.merge(keep, a, source=W, reason_en=why_en, reason_zh=why_zh)
    d.join_spans(keep, source=W, reason=why_en)


def trim_before(pid, year, reason):
    """Delete rulers whose reign ends before `year` (or ends in it, having begun earlier); clip rows that cross it."""
    for r in list(d.rulers(pid)):
        s, e = int(r['start']), int(r['end'] or 9999)
        if e < year or (e == year and s < year):
            d.delete_ruler(r['ruler_id'], reason=reason, source=W)
        elif s < year < e:
            d.set_ruler(r['ruler_id'], start=year, source=W, reason=reason)


def trim_after(pid, year, reason):
    """Delete rulers who begin at or after `year` and reign beyond it; clip rows that cross it."""
    for r in list(d.rulers(pid)):
        s, e = int(r['start']), int(r['end'] or 9999)
        if s >= year and e > year:
            d.delete_ruler(r['ruler_id'], reason=reason, source=W)
        elif s < year < e:
            d.set_ruler(r['ruler_id'], end=year, source=W, reason=reason)


def cut_row(pid, name, start, last, resume, reason):
    """Split one ruler row around a gap: the row ends in `last`, a copy resumes in `resume`."""
    r = next(x for x in d.rulers(pid) if x['ruler_id'] == rid(pid, name, start))
    end = r['end']
    d.set_ruler(r['ruler_id'], end=last, source=W, reason=reason)
    d.add_ruler(pid, role=r['role'], title_id=r['title_id'], name_en=r['name_en'], name_zh=r['name_zh'], start=resume,
                end=end, source=W, reason=reason)


B1 = ['P00041', 'P00058', 'P00068', 'P00078', 'P00089', 'P00090', 'P00097', 'P00117', 'P00129', 'P00142', 'P00176',
      'P00191', 'P00204', 'P00207', 'P00216', 'P00221', 'P00229', 'P00257', 'P00258', 'P00260', 'P00287', 'P00293',
      'P00297', 'P00304', 'P00316', 'P00317', 'P00319', 'P00322', 'P00326', 'P00328', 'P00333', 'P00346', 'P00352',
      'P00387', 'P00388', 'P00397', 'P00400']
NEW = {}                                   # 'NB' / 'NC' -> new polity IDs
BYZ_ID = 'P00142' if BYZ == 'merge' else 'P00176'

# ---- D2 legendary starts ---------------------------------------------------------------------------------------------
d.set_polity('P00068', evidence_tier='B', source=W)
span('P00068', start_precision=C, certainty=DIS)
span('P00058', start_precision=C, certainty=DIS)
span('P00078', start_precision=C)
if TRAD == 'documented':
    span('P00041', start=-683)
    trim_before('P00041', -683, 'legendary kings and life and decennial archons before the first annual archon (S34 case note)')
    d.set_polity('P00041', founder_en='', founder_zh='', source=W)
    span('P00297', start=726)
    trim_before('P00297', 726, 'traditional first doges not accepted by modern scholars (S34 case note)')
    d.set_polity('P00297', founder_en='Orso Ipato', founder_zh='奥尔索·伊帕托', source=W)
else:
    span('P00041', start_precision=C, certainty=DIS)
    span('P00297', start_precision=C, certainty=DIS)

# ---- D3/D4 Roman Empire, Byzantium, Nicaea ---------------------------------------------------------------------------
span('P00176', start=395)
trim_before('P00176', 395, 'emperors before 395 belong to the Roman Empire (P00142), where they are already listed')
d.set_polity('P00176', founder_en='Arcadius', founder_zh='阿卡狄乌斯', source=W)
if BYZ == 'merge':
    fold('P00142', ['P00176'], 'the Roman Empire continued in the East (Byzantine Empire) after 395',
         '罗马帝国于395年后延续于东方（拜占庭帝国）')
if NICAEA == 'fold':
    for r in list(d.rulers('P00558')):
        d.delete_ruler(r['ruler_id'], reason='duplicate of the Byzantine rows for the Nicaean emperors', source=W)
    d.add_gap(BYZ_ID, last_year=1204, resume_year=1261, source=W,
              reason_en='technical step: Nicaea (1204–1261) is folded into this span next')
    fold(BYZ_ID, ['P00558'], 'the Byzantine Empire in exile at Nicaea (capital lost, territory held, §3.3a)',
         '流亡尼西亚之拜占庭帝国（失首都而保有领土，§3.3a）')
    for p in d.phases(BYZ_ID):
        if p['start'] in ('1205',) or p['name_en'] == 'Refuge State and Anatolian Consolidation':
            d.set_phase(p['phase_id'], source=W, name_en='Empire in Exile at Nicaea',
                        reason='phase of the Byzantine Empire after the fold (S43 D4)')
else:  # 'r3'
    span(BYZ_ID, end=1204)
    for r in [r for r in d.rulers('P00558')]:
        d.delete_ruler(r['ruler_id'], reason='replaced by the Byzantine rows, which move here (R3 alternative)', source=W)
    late = [r['ruler_id'] for r in d.rulers(BYZ_ID) if int(r['start']) >= 1204 and int(r['end'] or 9999) > 1204]
    d.move_rulers(late, 'P00558', reason='Laskarid and Palaiologan emperors (R3 alternative)', source=W)
    span('P00558', end=1453)
    d.set_polity('P00558', name_en='Byzantine Empire', name_zh='拜占庭帝国', qualifier_en='Nicaean–Palaiologan',
                 qualifier_zh='尼西亚—巴列奥略', region_id='reg.south_europe', source=W)

# ---- D5–D7 ancient Balkan kingdoms -----------------------------------------------------------------------------------
if ODRYSIAN_END == -341:
    span('P00090', end=-341, drop_phases=True)
    trim_after('P00090', -341, 'later Thracian kings: continuation not established (S28 case note)')
else:
    span('P00090', end_precision=C)
if ILLYRIA == 'ardiaei':
    span('P00097', start=-260, start_precision=C, end=-168)
    trim_before('P00097', -260, "Bardylis's kingdom is a separate polity (S28 case note)")
    d.set_polity('P00097', founder_en='Pleuratus II', founder_zh='普琉拉图斯二世', source=W)
else:
    span('P00097', start_precision=C, end=-168)
span('P00117', start_precision=C)
if DACIA_START == -82:
    span('P00129', start=-81, drop_phases=True)      # drop the pre-unification phase, then set the start
    span('P00129', start=-82, start_precision=C)
    d.set_polity('P00129', founder_en='Burebista', founder_zh='布雷比斯塔', source=W)
else:
    span('P00129', start_precision=C)

# ---- D8/D9 title elevations, Croatia's end -----------------------------------------------------------------------------
CRO = 'P00328' if TITLES else 'P00397'
COR = 'P00316'
if TITLES:
    fold('P00316', ['P00400'], "the emir's proclamation as caliph (929): a change of the ruler's title by the same dynasty (v1.7)",
         '埃米尔称哈里发（929年）：同一王朝之君主称号变更（v1.7）')
    d.set_polity('P00316', name_en='Emirate and Caliphate of Córdoba', name_zh='科尔多瓦酋长国与哈里发国', source=W)
    fold('P00328', ['P00397'], "Tomislav's royal title (925): a change of the ruler's title by the same regime (v1.7)",
         '托米斯拉夫称王（925年）：同一政权之君主称号变更（v1.7）')
    d.set_polity('P00328', name_en='Kingdom of Croatia', name_zh='克罗地亚王国', source=W)
span('P00328', start_precision=C)
if CRO_END != 1102:
    span(CRO, int(d.spans(CRO)[-1]['span_no']), end=CRO_END)

# ---- D10–D12 Lombard and Norman southern Italy ------------------------------------------------------------------------
span('P00258', start_precision=C)
if SPOLETO_END != 776:
    span('P00258', end=SPOLETO_END)
    trim_after('P00258', SPOLETO_END, 'royal appointees and direct royal rule after 742 (I5 V1)')

fold('P00260', ['P00319'], "Arechis II's princely title after the fall of the Lombard kingdom (774): same ruler and regime (v1.7)",
     '伦巴第王国灭亡后阿雷基斯二世改称亲王（774年）：同一君主与政权（v1.7）')
span('P00260', start_precision=C)
d.delete_ruler(rid('P00260', 'Guy', 895), reason='Duke of Spoleto ruling Benevento during the gap 891–897', source=W)
d.add_gap('P00260', last_year=891, resume_year=897, source=W,
          reason_en='Byzantine occupation (891–895), then Spoletan rule under Guy IV (895–897)')
if BENEVENTO == 'strict':
    nb = d.split('P00260', 981, new={'name_en': 'Principality of Benevento', 'name_zh': '贝内文托亲王国',
                                     'founder_en': 'Pandulf II', 'founder_zh': '潘杜尔夫二世'},
                 old={'name_en': 'Duchy of Benevento', 'name_zh': '贝内文托公国'}, link='', source=W,
                 reason_en='Benevento separated from the union with Capua under a branch of the Capuan house (981)',
                 reason_zh='贝内文托在卡普阿王室一支治下脱离与卡普阿之联合（981年）')
    NEW['NB'] = nb
    span('P00260', 2, end=900, drop_phases=True)
    trim_after('P00260', 900, 'Capuan princes after the conquest of 899–900: listed under Capua (P00352)')
    BEN_LATE = nb
else:
    d.set_polity('P00260', name_en='Principality of Benevento', name_zh='贝内文托亲王国', source=W)
    BEN_LATE = 'P00260'
d.delete_ruler(rid(BEN_LATE, 'Rudolf', 1053), reason='papal rector during the gap 1050–1054', source=W)
d.add_gap(BEN_LATE, last_year=1050, resume_year=1054, source=W,
          reason_en='princes expelled; Norman occupation, then papal rector (1050–1054)')
span(BEN_LATE, int(d.spans(BEN_LATE)[-1]['span_no']), end=1077)
trim_after(BEN_LATE, 1077, "Robert Guiscard's Norman rule after the end of the Lombard line (R2)")

span('P00352', start_precision=C)
CAP_LATE = 'P00352'
if CAPUA_SPLIT:
    nc = d.split('P00352', 1058, new={'name_en': 'Principality of Capua', 'name_zh': '卡普阿亲王国', 'qualifier_en': 'Norman',
                                      'qualifier_zh': '诺曼', 'founder_en': 'Richard I', 'founder_zh': '理查一世'},
                 old={'qualifier_en': 'Lombard', 'qualifier_zh': '伦巴第'}, link='', source=W,
                 reason_en='conquest by Richard Drengot, Count of Aversa (1058, R2 external)',
                 reason_zh='阿韦尔萨伯爵理查·德伦戈特征服（1058年，R2外部夺取）')
    NEW['NC'] = nc
    CAP_LATE = nc
d.add_gap(CAP_LATE, last_year=1135, resume_year=1137, source=W,
          reason_en="Roger II expelled Robert II and made his son Alfonso prince (1135–1137)")
cut_row(CAP_LATE, 'Robert II', 1127, 1135, 1137, 'expelled by Roger II (1135), restored with Lothair III (1137–1139)')

# ---- D13 Naples ------------------------------------------------------------------------------------------------------
if NAPLES_START == 840:
    span('P00287', start=841, drop_phases=True)
    span('P00287', start=840)
    trim_before('P00287', 840, 'dukes appointed by Byzantium before the elected, hereditary dukes (I5 V1)')
    d.set_polity('P00287', founder_en='Sergius I', founder_zh='塞尔吉乌斯一世', source=W)
d.add_gap('P00287', last_year=1027, resume_year=1029, source=W, reason_en='Pandulf IV of Capua held Naples (1027–1029)')
cut_row('P00287', 'Sergius IV', 1005, 1027, 1029, 'expelled by Pandulf IV of Capua (1027), restored (1029)')

# ---- D14 Barcelona ---------------------------------------------------------------------------------------------------
if BARCELONA_START != 801:
    span('P00326', start=BARCELONA_START)
    trim_before('P00326', BARCELONA_START, 'counts appointed by the Frankish kings before the hereditary line'
                if BARCELONA_START == 878 else 'counts before the break with the Capetians (988)')
    d.set_polity('P00326', founder_en='Wilfred I' if BARCELONA_START == 878 else 'Borrell II',
                 founder_zh='威弗雷德一世' if BARCELONA_START == 878 else '博雷利二世', source=W)

# ---- D15 Asturias and León -------------------------------------------------------------------------------------------
LEON = 'P00388'
if ASTURIAS == 'merge':
    span('P00304', end=910)
    fold('P00304', ['P00388'], 'capital moved from Oviedo to León and the realm divided within the same house (§3.2)',
         '同一王室内迁都奥维耶多至莱昂并分治（§3.2）')
    d.set_polity('P00304', name_en='Kingdom of León', name_zh='莱昂王国', source=W)
    LEON = 'P00304'
span('P00304', start_precision=C)

# ---- D16 gaps: Papal States, Serbia ----------------------------------------------------------------------------------
if GAPS:
    d.add_gap('P00317', last_year=1798, resume_year=1800, source=W,
              reason_en='Roman Republic under the French, then Neapolitan occupation (1798–1800)')
    d.set_ruler(rid('P00317', 'Pius VI', 1775), end=1798, source=W, reason='deposed as sovereign (February 1798); died a prisoner 1799')
    d.add_gap('P00317', last_year=1809, resume_year=1814, source=W, reason_en='annexed to the French Empire (1809–1814)')
    cut_row('P00317', 'Pius VII', 1800, 1809, 1814, 'Papal States annexed to France (1809), restored (1814)')
    d.add_gap('P00322', last_year=924, resume_year=927, source=W, reason_en='annexed by Bulgaria under Simeon (924–927)')
    d.set_ruler(rid('P00322', 'Časlav', 933), start=927, end=960, end_precision=C, source=W,
                reason='returned after Simeon\'s death (927; Ostrogorsky, Fine); died c. 960 (943/944 per the DAI)')
    span('P00322', 2, end=960, end_precision=C, certainty=DIS)
span('P00322', start_precision=C)

# ---- D17 Zahumlje ----------------------------------------------------------------------------------------------------
if ZACHLUMIA == 'michael':
    span('P00387', end=935, end_precision=C, drop_phases=True)
    trim_after('P00387', 935, "later rulers of Zahumlje: Ljutovid's principality is a separate case (Stage 7)")
span('P00387', start_precision=C)

# ---- D1 ruler fixes --------------------------------------------------------------------------------------------------
if NOTES:
    d.set_ruler(rid('P00041', 'Philokles', -322), end=-322, source=W, reason='archon 322/321 BCE; clipped to the span')
    for nm in ('Gaius Julius Caesar Augustus', 'Marcus Vipsanius Agrippa'):
        d.set_ruler(rid('P00089', nm, -27), end=-27, source=W, reason='consul of 27 BCE; clipped to the end of the Republic')
    span('P00346', start=849)
    d.set_ruler(rid('P00346', 'Siconulf', 851), start=849, source=W,
                reason='prince of Salerno from the Divisio of 849 (proclaimed at Salerno in 839) until his death (851)')
    span('P00333', start_precision=C)

# ---- D1 notes --------------------------------------------------------------------------------------------------------
NB, NC = NEW.get('NB'), NEW.get('NC')
DOC = TRAD == 'documented'
N = {
    'P00041': [(('Dated from the first annual archon, Kreon (683 BCE), where Athenian chronology becomes reliable; the kings and '
                 'the life and decennial archons listed from 1068 BCE are legendary (S34 case note). ' if DOC else
                 'Traditional chronology from Medon (1068 BCE): the kings and the life and decennial archons are legendary, and '
                 'the reliable record begins with the annual archons (Kreon, 683 BCE). ') +
                'Ends in 322 BCE, when Antipater imposed an oligarchy and a Macedonian garrison after the Lamian War (I2). Athens '
                'was free again at times (notably 287–262 BCE), but not as a lasting independent power; nominally a free city '
                'into the Roman period',
                ('自首位年任执政官克瑞翁（前683年）起算，雅典纪年自此可靠；前1068年以来之国王与终身、十年任执政官属传说（S34案例）。' if DOC else
                 '传统纪年自墨冬（前1068年）始：国王与终身、十年任执政官属传说，可靠记载始于年任执政官（克瑞翁，前683年）。') +
                '前322年拉米亚战争后安提帕特强设寡头政体与马其顿驻军而止（I2）。其后数度复得自由（尤以前287—前262年），然未再为持久之独立强国；'
                '名义上为自由城市至罗马时代')],
    'P00058': [('Dated from Agis I (c. 930 BCE), eponym of the Agiad house, whom modern scholars treat as possibly the first '
                'historical king; the earlier Heraclid kings are mythical. Ends in 192 BCE, when Nabis was murdered and Philopoemen '
                'forced Sparta into the Achaean League',
                '自亚基斯家族之名祖亚基斯一世（约前930年）起算，今人视其或为首位史实国王；此前赫拉克勒斯后裔诸王属神话。前192年纳比斯遇刺、'
                '菲洛波门迫斯巴达加入亚该亚同盟而止')],
    'P00068': [('Traditional dates (753–509 BCE, after Varro). No records of the regal period survive; the seven kings are known '
                'from later tradition, with archaeological support such as the Lapis Niger inscription naming a rex (tier B, I4)',
                '传统纪年（前753—前509年，依瓦罗）。王政时期无同时代记录传世；七王出自后世传说，另有考古佐证，如刻有rex（王）一词之黑石铭文'
                '（I4，B级）')],
    'P00078': [('Argead kingdom, dated from Perdiccas I (c. 653 BCE); the first five kings are names in Herodotus, and Amyntas I is '
                'the first with a reliable record. A Persian vassal c. 512–479 BCE that kept its own kings and army (I5, Rus model). '
                "Ends with Perseus's defeat at Pydna (168 BCE); the pretender Andriscus (149–148 BCE) falsely claimed to be Perseus's son",
                '阿吉德王朝之国，自佩尔狄卡斯一世（约前653年）起算；前五王仅见名于希罗多德，阿敏塔斯一世为首位有可靠记载者。约前512—前479年为'
                '波斯藩属，仍保其王统与军队（I5，罗斯模式）。前168年珀尔修斯败于彼得那而止；僭称者安德里斯库斯（前149—前148年）伪称珀尔修斯之子')],
    'P00089': [('From the expulsion of Tarquinius Superbus (traditional date 509 BCE) to the settlement of January 27 BCE, when '
                'Octavian received the name Augustus (R1)',
                '自驱逐塔克文·苏佩布（传统年份前509年）至前27年1月之安排，屋大维获称奥古斯都（R1）')],
    'P00090': [(('Thracian kingdom founded by Teres I (c. 480 BCE). Ends when Philip II of Macedon conquered Thrace and deposed '
                 'Cersobleptes (342–341 BCE). The later Odrysian kings (Seuthes III from c. 330 BCE; a reduced kingdom into the '
                 '1st century BCE, then the Sapaean client kingdom to 46 CE) are not counted as its continuation: Seuthes III\'s '
                 'descent from the earlier house is uncertain (§3.3, S28 case note)') if ODRYSIAN_END == -341 else
                ('Thracian kingdom founded by Teres I (c. 480 BCE). Conquered by Philip II (342–341 BCE) and revived under Seuthes '
                 'III (c. 330–300 BCE); fragmented after c. 300 BCE, with few known kings. Ends c. 30 BCE, when the Odrysian heartland '
                 'passed to the Sapaean kingdom, a Roman client (I2) annexed in 46 CE'),
                ('色雷斯王国，特雷斯一世（约前480年）所建。前342—前341年马其顿腓力二世征服色雷斯、废凯尔索布勒普特斯而止。其后之奥德里西亚诸王'
                 '（约前330年起之修塞斯三世；至前1世纪之残余王国，继以罗马附庸萨佩伊王国至46年）不计为其延续：修塞斯三世与前代王室之血缘不明'
                 '（§3.3，S28案例）') if ODRYSIAN_END == -341 else
                ('色雷斯王国，特雷斯一世（约前480年）所建。前342—前341年为腓力二世所征服，修塞斯三世时复兴（约前330—前300年）；约前300年后'
                 '分裂，王名少见。约前30年奥德里西亚腹地归于罗马附庸萨佩伊王国（I2，46年被并）而止'))],
    'P00097': [(('The Ardiaean–Labeatan kingdom, from Pleuratus II (c. 260 BCE); under Agron and Teuta it was the leading Illyrian '
                 'state. ' if ILLYRIA == 'ardiaei' else
                 'Illyrian kingdom from Bardylis (c. 400 BCE, the first undisputed king), under kings of several peoples; the '
                 'Ardiaean kingdom of Agron and Teuta (from c. 260 BCE) was its strongest form. ') +
                'Ends when the Romans captured Gentius at Scodra (168 BCE) and divided his kingdom into client districts (I2); '
                "enwiki's infobox gives 135 BCE, the last Roman campaign against the Ardiaei" +
                ('. Earlier Illyrian kingdoms (Bardylis c. 400–358 BCE, the Taulantii under Glaukias) are separate polities, not '
                 'yet recorded (§3.3, S28 case note)' if ILLYRIA == 'ardiaei' else ''),
                ('阿尔迪埃—拉贝阿特王国，自普琉拉图斯二世（约前260年）起算；阿格隆与特乌塔时为伊利里亚最强之国。' if ILLYRIA == 'ardiaei' else
                 '伊利里亚王国，自首位无争议之王巴底利斯（约前400年）起算，历数族之王；阿格隆与特乌塔之阿尔迪埃王国（约前260年起）为其最盛。') +
                '前168年罗马于斯库台俘根提乌斯、分其国为附庸区而止（I2）；英文维基信息框作前135年，即罗马对阿尔迪埃人之最后战役' +
                ('。此前之伊利里亚诸王国（巴底利斯约前400—前358年、格劳基亚斯之陶兰提人）为另外之政体，尚未收录（§3.3，S28案例）'
                 if ILLYRIA == 'ardiaei' else ''))],
    'P00117': [('Dardanian kingdom, dated from Longarus (c. 231 BCE), the first king with a datable reign. No kings are recorded '
                'after Monunius II (c. 167 BCE); Dardania stayed outside Roman rule until Marcus Licinius Crassus annexed it (28 BCE)',
                '达达尼亚王国，自首位在位年可考之隆加鲁斯（约前231年）起算。莫努尼乌斯二世（约前167年）后无王名可考；达达尼亚至前28年方为'
                '马库斯·李锡尼·克拉苏所并')],
    'P00129': [(('Kingdom formed when Burebista united the Getae and Dacians (c. 82 BCE); earlier kings such as Rubobostes and Oroles '
                 'ruled smaller tribal realms. ' if DACIA_START == -82 else
                 'Dated from c. 168 BCE as in the enwiki infobox (kings Rubobostes and Oroles); united under Burebista (c. 82 BCE). ') +
                "After Burebista's death (44 BCE) the realm split into rival kingdoms; the line of Sarmizegetusa continued, and "
                "Decebalus reunited Dacia (c. 86). Ends with Trajan's conquest (106)",
                ('布雷比斯塔统一盖塔人与达契亚人（约前82年）而成之王国；此前鲁博博斯特斯、奥罗莱斯等仅治较小部落。' if DACIA_START == -82 else
                 '依英文维基信息框自约前168年起算（鲁博博斯特斯、奥罗莱斯诸王）；布雷比斯塔时统一（约前82年）。') +
                '布雷比斯塔死后（前44年）分裂为数国；萨尔米泽杰图萨一系延续，德切巴卢斯（约86年）重归统一。106年图拉真征服而止')],
    'P00191': [('The western court after the death of Theodosius I (395). Ends when Odoacer deposed Romulus Augustulus (476); '
                'nominally continued until the death of Julius Nepos in Dalmatia (480)',
                '狄奥多西一世死后（395年）之西部朝廷。476年奥多亚克废罗慕路斯·奥古斯都路斯而止；名义上延续至尤利乌斯·尼波斯死于达尔马提亚（480年）')],
    'P00204': [('Kingdom founded when the Suebi entered Hispania (409) and settled in Gallaecia. Its history between c. 469 and 550 '
                'is almost unrecorded, so no kings are listed for those years: a gap in the sources, not in the kingdom. Ends with '
                'the Visigothic conquest under Leovigild (585)',
                '苏维汇人入西班牙（409年）并定居加利西亚而建。约469至550年间几无记载，故无王名：此为史料之缺，非王国中断。585年为西哥特王'
                '利奥维吉尔德所灭')],
    'P00207': [('From the settlement of the Visigoths in Aquitaine under Theodoric I (418), as federates whose subordination to Rome '
                'was nominal (I1); centred on Hispania after Vouillé (507). After the Umayyad conquest of Toledo (711) Achila II '
                'and Ardo held out in the north-east and Septimania; ends 721',
                '自狄奥多里克一世率西哥特人定居阿基坦（418年）起算，名为罗马同盟者，实属名义从属（I1）；武耶之战（507年）后以西班牙为中心。'
                '倭马亚军攻陷托莱多（711年）后，阿基拉二世与阿尔多据守东北部与塞普提曼尼亚；721年止')],
    'P00216': [("Kingdom formed after the Gepids' victory over the Huns at the Nedao (454). Kings between c. 489 and 504 are unknown. "
                'Destroyed by the Lombards and Avars (567)',
                '格皮德人于内达奥河战胜匈人（454年）后所建。约489至504年间王名不详。567年为伦巴第人与阿瓦尔人所灭')],
    'P00221': [('Odoacer deposed Romulus Augustulus (476) and ruled Italy as king, nominally under the eastern emperor. Ends with his '
                'death at the hands of Theodoric (493)',
                '奥多亚克废罗慕路斯·奥古斯都路斯（476年），以王号统治意大利，名义上奉东罗马皇帝。493年为狄奥多里克所杀而止')],
    'P00229': [("From Theodoric's capture of Ravenna (493). Ends with the defeat and death of Teia at Mons Lactarius (552/553) in "
                "Justinian's Gothic War",
                '自狄奥多里克攻取拉文纳（493年）起算。查士丁尼哥特战争中，泰亚于拉克塔里乌斯山败亡（552/553年）而止')],
    'P00257': [("From Alboin's invasion of Italy (568). The Rule of the Dukes (574–584), when no king was chosen, is a phase: the "
                "dukes went on governing the kingdom's territory, and Authari, son of King Cleph, restored the kingship (584). Ends "
                "with Charlemagne's capture of Pavia (774)",
                '自阿尔博因入侵意大利（568年）起算。诸公统治时期（574—584年）未立国王，记为阶段：诸公仍治王国领土，前王克莱夫之子奥塔里复立王位'
                '（584年）。774年查理曼攻陷帕维亚而止')],
    'P00258': [(('Lombard duchy from Faroald I (c. 570), largely autonomous under the Lombard kings and included as a member state (I5). '
                 'Ends in 742, when King Liutprand deposed Transamund II for the second time and installed his nephew Agiprand: '
                 'thereafter the dukes were royal appointees and kings at times ruled Spoleto directly (I5 V1), until the Frankish '
                 'conquest (774–776)') if SPOLETO_END == 742 else
                ('Lombard duchy from Faroald I (c. 570), included as a member state (I5). Liutprand\'s interventions (739–744) and '
                 'the later royal appointees are phases; ends when Duke Hildeprand submitted to Charlemagne (776)'),
                ('伦巴第公国，自法罗阿尔德一世（约570年）起算，于伦巴第王治下高度自治，作为成员国收录（I5）。742年利乌特普兰德王再度废黜'
                 '特拉萨蒙德二世、立其侄阿吉普兰德而止：此后公爵由国王任命，国王时或直辖斯波莱托（I5 V1），直至法兰克征服（774—776年）')
                if SPOLETO_END == 742 else
                ('伦巴第公国，自法罗阿尔德一世（约570年）起算，作为成员国收录（I5）。利乌特普兰德之干预（739—744年）及其后国王所任公爵均为阶段；'
                 '776年希尔德普兰德公爵臣服查理曼而止'))],
    'P00293': [("From the treaty of 681, by which Byzantium recognised Asparuh's state south of the Danube. After the Byzantine capture "
                'of Preslav and of Boris II (971) the western lands stayed Bulgarian under the Cometopuli brothers, who led the state '
                'for Tsar Roman (977–991) until Samuel took the title (997): losing the capital while holding territory is not a gap '
                "(§3.3a). Ends with Basil II's conquest (1018)",
                '自681年条约起算，拜占庭借此承认阿斯帕鲁赫于多瑙河以南所建之国。拜占庭攻占普雷斯拉夫并俘鲍里斯二世（971年）后，西部仍归保加利亚，'
                '由科梅托普里兄弟为罗曼沙皇（977—991年）主政，至萨穆伊尔称沙皇（997年）：失首都而保有领土不构成中断（§3.3a）。1018年巴西尔二世征服而止')],
    'P00297': [(('Counted from Orso Ipato (726), the first historically attested doge; the traditional first doges Paolo Lucio '
                 'Anafesto (697) and Marcello Tegalliano are not accepted by modern scholars (S34 case note). ' if DOC else
                 'Traditional start 697 (Paolo Lucio Anafesto); the first historically attested doge is Orso Ipato (726). ') +
                'Byzantine overlordship was nominal (I1). The annual magistri militum (737–742) are a phase; Orso\'s son Teodato '
                'restored the dogeship (742). Ends with the abdication of Ludovico Manin before the French (12 May 1797)',
                ('自首位有史可证之总督奥尔索·伊帕托（726年）起算；传统所列首二任总督保罗·卢乔·安纳费斯托（697年）与马尔切洛·特加利亚诺不为今人所采'
                 '（S34案例）。' if DOC else '传统起点为697年（保罗·卢乔·安纳费斯托）；首位有史可证之总督为奥尔索·伊帕托（726年）。') +
                '拜占庭宗主权仅属名义（I1）。年任军事长官时期（737—742年）为阶段；奥尔索之子特奥达托恢复总督职（742年）。1797年5月12日卢多维科·'
                '马宁于法军前逊位而止')],
    'P00333': [('Kingdom of Pamplona from Íñigo Arista (c. 824). The unions with Aragon (1076–1134) and France (1284–1328) under related '
                'or inheriting houses are phases (§3.2). After Ferdinand of Aragon conquered Upper Navarre (1512) the Albret kings '
                'held Lower Navarre: capital lost, territory held (§3.3a). Henry III became Henry IV of France (1589); ends when '
                'Louis XIII incorporated Navarre into France (1620)',
                '潘普洛纳王国，自伊尼戈·阿里斯塔（约824年）起算。与阿拉贡（1076—1134年）及法兰西（1284—1328年）之联合由亲缘或继承王室所致，'
                '均为阶段（§3.2）。阿拉贡之斐迪南征服上纳瓦拉（1512年）后，阿尔布雷王室据守下纳瓦拉：失首都而保有领土（§3.3a）。亨利三世即位为'
                '法王亨利四世（1589年）；1620年路易十三将纳瓦拉并入法国而止')],
    'P00346': [('From the Divisio of 849, which partitioned the Lombard principality of Benevento and made Siconulf (proclaimed prince '
                'at Salerno in 839) prince of Salerno. Pandulf Ironhead of Capua succeeded by adoption (978); the rule of Manso of '
                "Amalfi, recognised as prince by Otto II (981–983), is a phase. Ends with Robert Guiscard's capture of Salerno (1077)",
                '自849年之分治协定起算，该协定分割伦巴第贝内文托亲王国，立西科努尔夫（839年于萨莱诺称亲王）为萨莱诺亲王。卡普阿之铁头潘杜尔夫'
                '以收养继位（978年）；阿马尔菲之曼索经奥托二世承认为亲王（981—983年），为阶段。1077年罗伯特·吉斯卡尔攻取萨莱诺而止')],
    'P00387': [(("Principality of Michael Višević (c. 910–935), who ruled Zahumlje independently for most of his reign, allied with "
                 "Bulgaria and later honoured by Byzantium. Zahumlje then passed under Časlav's Serbia and later Duklja; Ljutovid's "
                 "rule (c. 1039–1054), a century later and with no known link to Michael, is a separate case (Stage 7, §3.3)")
                if ZACHLUMIA == 'michael' else
                ('Principality of Zahumlje from Michael Višević (c. 910). Its rulers between c. 940 and 1039 are little known, and '
                 'the land was often subject to Serbia, Bulgaria, Duklja or Byzantium; Ljutovid (c. 1039–1054) was the last '
                 'independent ruler before Duklja conquered it (1054)'),
                ('米哈伊洛·维舍维奇之公国（约910—935年），在位大部时间独立统治扎胡姆列，与保加利亚结盟，后获拜占庭封衔。其后扎胡姆列归恰斯拉夫之'
                 '塞尔维亚，再归杜克利亚；百年后之柳托维德（约1039—1054年）与米哈伊洛无已知关联，另案处理（第7阶段，§3.3）')
                if ZACHLUMIA == 'michael' else
                ('扎胡姆列公国，自米哈伊洛·维舍维奇（约910年）起算。约940至1039年间统治者少为人知，其地常臣属塞尔维亚、保加利亚、杜克利亚或拜占庭；'
                 '柳托维德（约1039—1054年）为杜克利亚征服（1054年）前最后之独立统治者'))],
}
# Roman Empire / Byzantium
if BYZ == 'merge':
    N['P00142'] = [('From the settlement of 27 BCE (Augustus). After the death of Theodosius I (395) the western court is recorded '
                    'separately (Western Roman Empire, P00191); the empire continued in the East, conventionally the Byzantine Empire, '
                    + ('and survived the Latin occupation of Constantinople (1204–1261) at Nicaea, the capital lost but territory held '
                       '(§3.3a); ' if NICAEA == 'fold' else 'until the Fourth Crusade took Constantinople (1204, R3); ') +
                    ('ends with the Ottoman conquest of Constantinople (1453)' if NICAEA == 'fold' else
                     'the empire re-founded at Nicaea is recorded separately'),
                    '自前27年奥古斯都之安排起算。狄奥多西一世死后（395年）西部朝廷另行记录（西罗马帝国，P00191）；帝国延续于东方，惯称拜占庭帝国，' +
                    ('并于拉丁人占据君士坦丁堡期间（1204—1261年）延续于尼西亚，失首都而保有领土（§3.3a）；1453年奥斯曼攻陷君士坦丁堡而止'
                     if NICAEA == 'fold' else '至第四次十字军攻陷君士坦丁堡（1204年，R3）；重建于尼西亚之帝国另行记录'))]
else:
    N['P00142'] = [('From the settlement of 27 BCE (Augustus) to the death of Theodosius I (395), after which the empire was governed '
                    'by separate courts in the West and East; both successor polities are recorded as splitting from it (§4)',
                    '自前27年奥古斯都之安排至狄奥多西一世之死（395年），此后东西两廷分治；两继承政体均记为自其分出（§4）')]
    N['P00176'] = [('The Eastern Roman Empire, counted from the division of 395 (Arcadius); before then it is part of the Roman Empire '
                    '(P00142), so the conventional start at the dedication of Constantinople (330) is not used. ' +
                    ('After the Fourth Crusade took Constantinople (1204), the empire continued at Nicaea under Theodore I Laskaris, '
                     'son-in-law of Alexios III, with the patriarch and the imperial court, and recovered the capital in 1261: losing '
                     'the capital while holding territory is not a gap (§3.3a); Trebizond and Epirus were rival rump states. Ends with '
                     'the Ottoman conquest of Constantinople (1453)' if NICAEA == 'fold' else
                     'Ends when the Fourth Crusade took Constantinople (1204, R3); the empire re-founded at Nicaea is recorded as a '
                     'separate polity'),
                    '东罗马帝国，自395年分治（阿卡狄乌斯）起算；此前属罗马帝国（P00142），故不采君士坦丁堡落成（330年）之惯用起点。' +
                    ('第四次十字军攻陷君士坦丁堡（1204年）后，帝国以阿莱克修斯三世之婿狄奥多尔一世·拉斯卡里斯为帝、携牧首与朝廷延续于尼西亚，'
                     '1261年收复首都：失首都而保有领土不构成中断（§3.3a）；特拉布宗与伊庇鲁斯为相争之残余国家。1453年奥斯曼攻陷君士坦丁堡而止'
                     if NICAEA == 'fold' else '1204年第四次十字军攻陷君士坦丁堡而止（R3）；重建于尼西亚之帝国另为一政体'))]
if NICAEA == 'r3':
    N['P00558'] = [('Re-founded at Nicaea by Theodore I Laskaris after the fall of Constantinople (1204, R3: historiography treats the '
                    'Nicaean empire as distinct). Michael VIII Palaiologos recovered Constantinople (1261), a move of the capital by '
                    'the same state; ends with the Ottoman conquest (1453)',
                    '君士坦丁堡陷落（1204年）后狄奥多尔一世·拉斯卡里斯重建于尼西亚（R3：史学视尼西亚帝国为另一政权）。米哈伊尔八世·巴列奥略收复'
                    '君士坦丁堡（1261年），为同一国家之迁都；1453年奥斯曼征服而止')]
# Córdoba, Croatia
if TITLES:
    N['P00316'] = [('Umayyad emirate founded by Abd al-Rahman I (756), independent of the Abbasids. Abd al-Rahman III proclaimed '
                    "himself caliph (929): a change of the ruler's title by the same dynasty (v1.7), so the emirate and the caliphate "
                    'are one polity. The Hammudid caliphs (1016–1023, 1025–1027) are a phase of the civil war (Fitna of al-Andalus). '
                    'Ends when the notables of Córdoba abolished the caliphate (1031)',
                    '阿卜杜勒-拉赫曼一世所建之倭马亚埃米尔国（756年），独立于阿拔斯王朝。阿卜杜勒-拉赫曼三世自称哈里发（929年）：同一王朝之君主称号变更'
                    '（v1.7），故埃米尔国与哈里发国为同一政体。哈穆德家族之哈里发（1016—1023、1025—1027年）为内战（安达卢斯内乱）之阶段。1031年科尔多瓦'
                    '显贵废除哈里发制而止')]
    N['P00328'] = [('From Borna (c. 810), duke under Frankish overlordship; independent under Branimir (papal recognition, 879). '
                    "Tomislav took the title of king (925): a change of the ruler's title by the same regime (v1.7), so the duchy and "
                    'the kingdom are one polity. ' +
                    ('Ends with the death of Petar Snačić at Gvozd (1097) and the Hungarian takeover; Coloman was crowned King of '
                     'Croatia in 1102 (union with Hungary, I2)' if CRO_END == 1097 else
                     'Ends with the coronation of Coloman of Hungary as King of Croatia (1102), after the death of Petar Snačić at '
                     'Gvozd (1097): union with Hungary (I2)'),
                    '自法兰克宗主权下之博尔纳公爵（约810年）起算；布拉尼米尔时独立（879年获教宗承认）。托米斯拉夫称王（925年）：同一政权之君主称号变更'
                    '（v1.7），故公国与王国为同一政体。' +
                    ('1097年佩塔尔·斯纳契奇战死于格沃兹德山、匈牙利接管而止；1102年科洛曼加冕为克罗地亚国王（与匈牙利联合，I2）' if CRO_END == 1097 else
                     '1097年佩塔尔·斯纳契奇战死于格沃兹德山后，1102年匈牙利之科洛曼加冕为克罗地亚国王而止：与匈牙利联合（I2）'))]
else:
    N['P00316'] = [('Umayyad emirate founded by Abd al-Rahman I (756), independent of the Abbasids. Ends when Abd al-Rahman III '
                    'proclaimed himself caliph (929)', '阿卜杜勒-拉赫曼一世所建之倭马亚埃米尔国（756年），独立于阿拔斯王朝。929年阿卜杜勒-拉赫曼三世'
                    '自称哈里发而止')]
    N['P00400'] = [('Proclaimed by Abd al-Rahman III (929). The Hammudid caliphs (1016–1023, 1025–1027) are a phase of the Fitna. '
                    'Ends when the notables of Córdoba abolished the caliphate (1031)',
                    '阿卜杜勒-拉赫曼三世宣布（929年）。哈穆德家族之哈里发（1016—1023、1025—1027年）为内乱之阶段。1031年科尔多瓦显贵废除哈里发制而止')]
    N['P00328'] = [('From Borna (c. 810), duke under Frankish overlordship; independent under Branimir (879). Ends when Tomislav '
                    'took the title of king (925)', '自法兰克宗主权下之博尔纳公爵（约810年）起算；布拉尼米尔时独立（879年）。925年托米斯拉夫称王而止')]
    N['P00397'] = [('Tomislav took the title of king (925). ' + ('Ends with the death of Petar Snačić at Gvozd (1097); Coloman was '
                    'crowned in 1102 (I2)' if CRO_END == 1097 else 'Ends with the coronation of Coloman of Hungary (1102, I2)'),
                    '托米斯拉夫称王（925年）。' + ('1097年佩塔尔·斯纳契奇战死于格沃兹德山而止；1102年科洛曼加冕（I2）' if CRO_END == 1097 else
                                       '1102年匈牙利之科洛曼加冕而止（I2）'))]
# Benevento
BEN1 = ('Lombard duchy from Zotto (c. 577), the most autonomous of the Lombard duchies (I5); the royal impositions of 733–742 '
        '(Liutprand) and 758 (Desiderius) are phases, as the ducal house and then the line of Arechis II kept the duchy. After the '
        'fall of the Lombard kingdom (774) Arechis II took the title of prince and ruled as a sovereign: a change of title by the '
        'same regime (v1.7), so the duchy and the principality are one polity. Salerno was partitioned off in 849',
        '伦巴第公国，自佐托（约577年）起算，为伦巴第诸公国中最自治者（I5）；733—742年（利乌特普兰德）与758年（德西德里乌斯）国王所立公爵'
        '为阶段，因公爵家族及其后阿雷基斯二世一系仍保公国。伦巴第王国灭亡（774年）后阿雷基斯二世改称亲王、行主权：同一政权之称号变更（v1.7），'
        '故公国与亲王国为同一政体。849年分出萨莱诺')
BEN_GAP = ('After a gap (891–897: Byzantine occupation, then rule by Guy IV of Spoleto), Radelchis II of the princely house was '
           'restored (897). ', '经中断（891—897年：拜占庭占领，继为斯波莱托之居伊四世统治）后，亲王家族之拉德尔基斯二世复位（897年）。')
BEN_END = ("Ends with the death of Landulf VI (1077), when Benevento passed to the papacy; Robert Guiscard's rule (1078–1081) "
           'is a Norman conquest, not a continuation (R2)',
           '1077年兰杜尔夫六世死、贝内文托归教宗而止；罗伯特·吉斯卡尔之统治（1078—1081年）属诺曼征服，非其延续（R2）')
BEN_GAP2 = ('After a gap (1050–1054: the citizens expelled the princes; Norman occupation, then a papal rector), Pandulf III and '
            'Landulf VI returned as papal vassals (1054). ',
            '经中断（1050—1054年：市民逐亲王；诺曼占领，继为教宗代理人）后，潘杜尔夫三世与兰杜尔夫六世以教宗封臣身份复位（1054年）。')
if BENEVENTO == 'strict':
    N['P00260'] = [BEN1, (BEN_GAP[0] + 'Ends when Atenulf I of Capua conquered Benevento and joined it to Capua as one principality '
                          '(899–900, R2); a principality under a branch of the Capuan house separated again in 981 (recorded separately)',
                          BEN_GAP[1] + '899—900年卡普阿之阿泰努尔夫一世征服贝内文托、并入卡普阿为一亲王国而止（R2）；981年卡普阿王室一支治下之亲王国'
                          '再度分立（另行记录）')]
    N[NB] = [('Formed in 981, when the Beneventans set up Pandulf II, of a branch of the Capuan princely house, after the death of '
              'Pandulf Ironhead, ending the union with Capua (split from Capua)',
              '981年铁头潘杜尔夫死后，贝内文托人立卡普阿亲王家族旁支之潘杜尔夫二世，终结与卡普阿之联合（自卡普阿分出）'),
             (BEN_GAP2[0] + BEN_END[0], BEN_GAP2[1] + BEN_END[1])]
else:
    N['P00260'] = [(BEN1[0] + '. The conquest by Atenulf I of Capua (899–900) joined Benevento and Capua under one house until 981, '
                    'recorded as a phase', BEN1[1] + '。卡普阿之阿泰努尔夫一世征服（899—900年）使贝内文托与卡普阿同归一家至981年，记为阶段'),
                   (BEN_GAP[0] + 'From 981 a branch of the Capuan house ruled Benevento alone',
                    BEN_GAP[1] + '981年起卡普阿王室一支单独统治贝内文托'),
                   (BEN_GAP2[0] + BEN_END[0], BEN_GAP2[1] + BEN_END[1])]
# Capua
CAP_A = ('Lombard Capua, independent of Salerno from 861/862 under counts of the Landulfid house; Atenulf I took the title of '
         'prince (887) and conquered Benevento (899–900), declaring the two principalities one (until 981). Guaimar IV of Salerno '
         'held Capua by imperial grant (1038–1047), a phase',
         '伦巴第之卡普阿，861/862年起于兰杜尔夫家族诸伯治下脱离萨莱诺；阿泰努尔夫一世称亲王（887年），征服贝内文托（899—900年）并宣布两亲王国'
         '合一（至981年）。萨莱诺之瓜伊马尔四世受帝封领有卡普阿（1038—1047年），为阶段')
CAP_GAP = ('After a gap (1135–1137: Roger II of Sicily expelled Robert II and made his son Alfonso prince), Robert II returned with '
           'Emperor Lothair III\'s support (1137). Ends with the Treaty of Mignano (1139), when Capua passed for good to the Kingdom '
           'of Sicily', '经中断（1135—1137年：西西里之罗杰二世逐罗伯特二世、立其子阿方索为亲王）后，罗伯特二世得皇帝洛泰尔三世之助复位（1137年）。'
           '1139年米尼亚诺条约后卡普阿终归西西里王国而止')
if CAPUA_SPLIT:
    N['P00352'] = [(CAP_A[0] + '. Ends with the conquest by Richard Drengot, Count of Aversa (1058, R2); Landulf VIII kept the city '
                    'until 1062', CAP_A[1] + '。1058年阿韦尔萨伯爵理查·德伦戈特征服而止（R2）；兰杜尔夫八世保有城市至1062年')]
    N[NC] = [("Norman principality of the Drengot house, from Richard I's conquest (1058). Ends when Roger II of Sicily expelled "
              'Robert II (1135)', '德伦戈特家族之诺曼亲王国，自理查一世征服（1058年）起算。1135年西西里之罗杰二世逐罗伯特二世而止'),
             CAP_GAP]
else:
    N['P00352'] = [(CAP_A[0] + '. The conquest by Richard Drengot, Count of Aversa (1058), is a phase. Ends when Roger II of Sicily '
                    'expelled Robert II (1135)', CAP_A[1] + '。阿韦尔萨伯爵理查·德伦戈特之征服（1058年）为阶段。1135年西西里之罗杰二世逐罗伯特二世而止'),
                   CAP_GAP]
# Naples
N['P00287'] = [(('Byzantine duchy whose dukes were appointed from Constantinople or Sicily until Sergius I was elected (840) and made '
                 'the office hereditary; counted from then, when Naples became de facto independent (I5 V1). Papal suzerainty from '
                 '763 and the elected Stephen III (821) were steps towards it') if NAPLES_START == 840 else
                ('From Basil (661), the first local duke, whose subjection to the emperor soon became nominal; papal suzerainty from '
                 '763; hereditary dukes from Sergius I (840)'),
                ('拜占庭公国，公爵由君士坦丁堡或西西里任命，至塞尔吉乌斯一世当选（840年）并使公位世袭；自此起算，那不勒斯实际独立（I5 V1）。'
                 '763年起奉教宗宗主权及821年选立斯特凡诺三世为其先声') if NAPLES_START == 840 else
                ('自首位本地公爵巴西尔（661年）起算，其对皇帝之臣属不久即流于名义；763年起奉教宗宗主权；塞尔吉乌斯一世（840年）起公位世袭')),
               ('After a gap (1027–1029: Pandulf IV of Capua held the city), Duke Sergius IV returned (1029). Ends when Sergius VII '
                'surrendered to Roger II of Sicily (1137)',
                '经中断（1027—1029年：卡普阿之潘杜尔夫四世据有该城）后，塞尔吉乌斯四世公爵复位（1029年）。1137年塞尔吉乌斯七世降于西西里之罗杰二世而止')]
# Barcelona
N['P00326'] = [({878: 'Carolingian county; counted from Wilfred the Hairy (878), the last count appointed by the Frankish king, whose '
                      'descendants held Barcelona by inheritance (as with the Tahirids and Samanids, I5). ',
                 801: 'Carolingian county from the Frankish conquest (801); counts were appointed by the Frankish kings until Wilfred '
                      'the Hairy (878), whose descendants held Barcelona by inheritance. ',
                 988: 'Counted from 988, when Borrell II refused to renew homage to Hugh Capet; before then a Carolingian county, '
                      'hereditary from Wilfred the Hairy (878). '}[BARCELONA_START] +
                ('Borrell II\'s break with the Capetians (988) ended even nominal dependence. ' if BARCELONA_START != 988 else '') +
                'Ramon Berenguer IV married Petronilla of Aragon (1137); ends when their son Alfonso II inherited both realms '
                '(1162, Crown of Aragon)',
                {878: '加洛林伯国；自威弗雷德（多毛者，878年）起算，其为法兰克王所任最后一位伯爵，其后裔世袭巴塞罗那（如塔希尔与萨曼王朝之例，I5）。',
                 801: '加洛林伯国，自法兰克征服（801年）起算；伯爵由法兰克王任命，至威弗雷德（多毛者，878年），其后裔世袭巴塞罗那。',
                 988: '自988年博雷利二世拒绝向于格·卡佩续行臣礼起算；此前为加洛林伯国，自威弗雷德（878年）起世袭。'}[BARCELONA_START] +
                ('博雷利二世与卡佩王朝决裂（988年）后连名义从属亦止。' if BARCELONA_START != 988 else '') +
                '拉蒙·贝伦格尔四世娶阿拉贡之佩特罗妮拉（1137年）；1162年二人之子阿方索二世兼承两国（阿拉贡联合王国）而止')]
# Asturias and León
if ASTURIAS == 'merge':
    N['P00304'] = [("The Astur-Leonese kingdom, from Pelagius's revolt (c. 718). Alfonso III's sons moved the royal seat from Oviedo to "
                    'León (910) and divided the realm (García I in León, Ordoño II in Galicia, Fruela II in Asturias) until it was '
                    'reunited under Fruela II (924): a capital move and division within the same house (§3.2), so Asturias and León '
                    'are one polity, with the conventional names as historiographic names. Ferdinand I of Castile gained León through '
                    "his wife Sancha, Bermudo III's heir (1037). Ends with the definitive union with Castile under Ferdinand III (1230, R1)",
                    '阿斯图里亚斯—莱昂王国，自佩拉约起事（约718年）起算。阿方索三世诸子迁王廷于莱昂（910年）并分治（加西亚一世治莱昂、奥尔多尼奥二世治'
                    '加利西亚、弗鲁埃拉二世治阿斯图里亚斯），至弗鲁埃拉二世重归统一（924年）：同一王室内之迁都与分治（§3.2），故阿斯图里亚斯与莱昂为同一'
                    '政体，惯称作为史学名称。卡斯蒂利亚之斐迪南一世经其妻、贝尔穆多三世继承人桑查得莱昂（1037年）。1230年斐迪南三世时与卡斯蒂利亚永久合并'
                    '而止（R1）')]
else:
    N['P00304'] = [("From Pelagius's revolt (c. 718). Ends in 924, when Fruela II, king in Asturias since the division of 910, succeeded "
                    'in León; the Kingdom of León (from 910) overlaps it', '自佩拉约起事（约718年）起算。910年分治以来治阿斯图里亚斯之弗鲁埃拉二世'
                    '于924年继承莱昂而止；莱昂王国（910年起）与之重叠')]
    N['P00388'] = [("From the move of the royal seat to León by Alfonso III's sons (910). Ends with the definitive union with Castile under "
                    'Ferdinand III (1230, R1)', '自阿方索三世诸子迁王廷于莱昂（910年）起算。1230年斐迪南三世时与卡斯蒂利亚永久合并而止（R1）')]
# Papal States, Serbia
if GAPS:
    N['P00317'] = [('From the Donation of Pepin (756). Ends with the French occupation of Rome and the Roman Republic (February 1798); '
                    'Pius VI died a prisoner in France (1799)', '自丕平献土（756年）起算。1798年2月法军占领罗马、成立罗马共和国而止；庇护六世1799年'
                    '囚死于法国'),
                   ('After a gap (1798–1800: Roman Republic under the French, then Neapolitan occupation), Pius VII, elected at Venice, '
                    're-entered Rome (July 1800) and papal government resumed (§3.3: an elected successor of the same state). Ends when '
                    'Napoleon annexed the Papal States to France (1809)', '经中断（1798—1800年：法国卵翼之罗马共和国，继为那不勒斯占领）后，'
                    '于威尼斯当选之庇护七世重返罗马（1800年7月），教廷政府恢复（§3.3：同一国家依其程序选出之继任者）。1809年拿破仑将教宗国并入法国而止'),
                   ('After a gap (1809–1814: annexed to the French Empire), Pius VII himself returned (May 1814). The Roman Republic of '
                    '1849 lasted less than a year (§3.3a). Ends with the Italian capture of Rome (20 September 1870)',
                    '经中断（1809—1814年：并入法兰西帝国）后，庇护七世本人返回（1814年5月）。1849年罗马共和国不足一年（§3.3a）。1870年9月20日'
                    '意大利攻占罗马而止')]
    N['P00322'] = [('Vlastimirović principality, from Višeslav (c. 780), the first ruler known by name. Ends in 924, when Simeon of '
                    'Bulgaria annexed Serbia', '弗拉斯蒂米罗维奇家族之公国，自首位留名之统治者维舍斯拉夫（约780年）起算。924年保加利亚之西美昂吞并塞尔维亚而止'),
                   ("After a gap (924–927: annexed by Bulgaria), Časlav, of an exiled branch of the Vlastimirović house, restored the "
                    "principality after Simeon's death (927; 933 in some reckonings) as a Byzantine vassal. Ends with his death "
                    '(c. 960; 943/944 by the De Administrando Imperio): the dynasty\'s record ends and the realm broke up, Byzantium '
                    'taking Ras by 971', '经中断（924—927年：为保加利亚所并）后，弗拉斯蒂米罗维奇家族流亡支系之恰斯拉夫于西美昂死后复国（927年；或作933年），'
                    '为拜占庭藩属。其死（约960年；《帝国行政论》作943/944年）而止：王朝记载至此终结，国土瓦解，拜占庭至971年取拉斯')]
if NOTES:
    alive = {p['polity_id'] for p in d.t['polities']}
    for pid, notes in N.items():
        if pid in alive:
            sp = d.spans(pid)
            if len(sp) != len(notes):
                raise SystemExit(f'{pid}: {len(sp)} spans but {len(notes)} notes')
            for s, (en, zh) in zip(sp, notes):
                span(pid, int(s['span_no']), note_en=en, note_zh=zh)
    for pid in B1 + list(NEW.values()):
        if pid in alive:
            for s in d.spans(pid):
                if s['source'] != W:
                    span(pid, int(s['span_no']))
    # names
    for pid, ntype, en, zh, a, b in (
            ('P00078', 'alternative', 'Macedon', '马其顿', '', ''),
            ('P00317', 'alternative', 'State of the Church', '教会国', '', ''),
            (BYZ_ID, 'historiographic', 'Eastern Roman Empire', '东罗马帝国', 395 if BYZ == 395 else 395, 1453 if NICAEA == 'fold' else 1204),
            ('P00287', 'alternative', 'Duchy of Naples', '那不勒斯公国', '', ''),):
        if pid in alive:
            d.add_name(pid, ntype, en, zh, start=a, end=b, source=W)
    if NICAEA == 'fold':
        d.add_name(BYZ_ID, 'historiographic', 'Empire of Nicaea', '尼西亚帝国', start=1204, end=1261, source=W,
                   note_en='The empire in exile after the Fourth Crusade', note_zh='第四次十字军后之流亡帝国')
    if BYZ == 'merge':
        d.add_name('P00142', 'historiographic', 'Byzantine Empire', '拜占庭帝国', start=395, end=1453 if NICAEA == 'fold' else 1204, source=W)
    if TITLES:
        d.add_name('P00316', 'historiographic', 'Emirate of Córdoba', '科尔多瓦酋长国', start=756, end=929, source=W)
        d.add_name('P00316', 'historiographic', 'Caliphate of Córdoba', '科尔多瓦哈里发国', start=929, end=1031, source=W)
        d.add_name('P00316', 'alternative', 'Umayyads of Córdoba', '后倭马亚王朝', source=W)
        d.add_name('P00328', 'historiographic', 'Duchy of Croatia', '克罗地亚公国', start=812, end=925, source=W)
        d.add_name('P00328', 'historiographic', 'Kingdom of Croatia', '克罗地亚王国', start=925, end=CRO_END, source=W)
    if ASTURIAS == 'merge':
        d.add_name('P00304', 'historiographic', 'Kingdom of Asturias', '阿斯图里亚斯王国', start=718, end=910, source=W)
        d.add_name('P00304', 'historiographic', 'Kingdom of León', '莱昂王国', start=910, end=1230, source=W)
    d.add_name('P00260', 'historiographic', 'Duchy of Benevento', '贝内文托公国', start=577, end=774, source=W)
    d.add_name('P00260', 'historiographic', 'Principality of Benevento', '贝内文托亲王国', start=774,
               end=900 if BENEVENTO == 'strict' else 1077, source=W)

# ---- attribute ranges inherited from merged polities are clipped to the new spans -----------------------------------
for pid in {p['polity_id'] for p in d.t['polities']} & set(B1 + list(NEW.values())):
    sp = d.spans(pid)
    lo, hi = int(sp[0]['start']), sp[-1]['end']
    for a in [a for a in d.t['polity_attributes'] if a['polity_id'] == pid]:
        if hi and a['end'] and int(a['end']) > int(hi):
            d._note('set_attribute', pid, f'{a["attribute"]} {a["value_id"]}: end {a["end"]} -> {hi} (span end)', W)
            a['end'] = hi; d._touch('polity_attributes')
        if a['start'] and int(a['start']) < lo:
            d._note('set_attribute', pid, f'{a["attribute"]} {a["value_id"]}: start {a["start"]} -> {lo} (span start)', W)
            a['start'] = str(lo); d._touch('polity_attributes')

# ---- D18 relations and lineage ---------------------------------------------------------------------------------------
if RELATIONS:
    alive = {p['polity_id'] for p in d.t['polities']}

    def rel(a, b, y, en='', zh='', t='succeeded_by', end=''):
        if a in alive and b in alive and a != b:
            d.add_relation(a, b, t, start=y, end=end, source=W, note_en=en, note_zh=zh)
    rel('P00068', 'P00089', -509, 'Monarchy abolished (R1)', '废除王政（R1）')
    rel('P00089', 'P00142', -27, 'Principate of Augustus (R1)', '奥古斯都元首制（R1）')
    rel('P00191', 'P00142', 395, 'Western court after the death of Theodosius I', '狄奥多西一世死后之西部朝廷', t='split_from')
    rel('P00176', 'P00142', 395, 'Eastern court after the death of Theodosius I', '狄奥多西一世死后之东部朝廷', t='split_from')
    rel('P00191', 'P00221', 476, 'Odoacer deposed Romulus Augustulus', '奥多亚克废罗慕路斯·奥古斯都路斯')
    rel('P00221', 'P00229', 493, "Theodoric's conquest of Italy", '狄奥多里克征服意大利')
    rel('P00304', 'P00207', '', 'Asturian kings claimed the Visigothic inheritance (Neo-Gothic ideology)',
        '阿斯图里亚斯诸王自称承袭西哥特王国（新哥特意识）', t='claims_succession_of')
    rel('P00316', 'P00286', '', 'Founded by an Umayyad prince who escaped the Abbasid revolution', '由逃脱阿拔斯革命之倭马亚王子所建',
        t='claims_succession_of')
    rel('P00326', 'P00539', 1162, 'Union with Aragon under Alfonso II', '阿方索二世时与阿拉贡合并', t='merged_into')
    rel('P00078', 'P00085', -512, 'Persian vassal under Amyntas I and Alexander I', '阿敏塔斯一世与亚历山大一世时为波斯藩属',
        t='vassal_of', end=-479)
    rel('P00322', BYZ_ID, 927, 'Časlav ruled as a Byzantine vassal', '恰斯拉夫为拜占庭藩属', t='vassal_of', end=960)
    if not TITLES:
        rel('P00316', 'P00400', 929, 'Caliphate proclaimed', '宣布哈里发国')
        rel('P00328', 'P00397', 925, 'Royal title', '称王')
    if ASTURIAS != 'merge':
        rel('P00304', 'P00388', 924, 'Fruela II succeeded in León', '弗鲁埃拉二世继承莱昂')
    if NB:
        rel(NB, 'P00352', 981, 'Separated from the union with Capua', '脱离与卡普阿之联合', t='split_from')
    if NC:
        rel('P00352', NC, 1058, 'Norman conquest (R2)', '诺曼征服（R2）')
    if NICAEA == 'r3':
        rel(BYZ_ID, 'P00558', 1204, 'Re-founded at Nicaea after the Fourth Crusade (R3)', '第四次十字军后重建于尼西亚（R3）')
    d.add_lineage('Ancient Rome', '古罗马', [p for p in ('P00068', 'P00089', 'P00142', 'P00191') if p in alive], source=W,
                  note_en='The Roman state from the regal period to the end of the western empire. The Eastern Roman (Byzantine) '
                          'Empire split from the Roman Empire in 395 ' +
                          ('and is outside the lineage' if BYZ != 'merge' else 'and is recorded inside the Roman Empire (P00142)'),
                  note_zh='自王政时期至西部帝国终结之罗马国家。东罗马（拜占庭）帝国于395年自罗马帝国分出，' +
                          ('不在本谱系内' if BYZ != 'merge' else '记于罗马帝国（P00142）之内'))

d.save()
