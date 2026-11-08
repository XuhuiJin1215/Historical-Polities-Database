"""S56 — Stage 2.12, regional pass G09 East Europe and the Americas, batch B3: pre-Columbian states, North America, Mexico and
Central America (28 sheet rows).

Mutal, Kaan, Toltec Empire, League of Mayapan, Purépecha Empire, Aztec Empire; United States, Vermont Republic, Republic of Texas,
Confederate States, Canada; First and Second Mexican Empires, the Mexican republic (First Federal Republic, Centralist Republic,
United Mexican States), Republic of Yucatán; Federal Republic of Central America, State of Los Altos, Costa Rica (Free State, First
and Second Republics), Nicaragua, Guatemala, Honduras, El Salvador, Panama, Belize. Spans checked against English Wikipedia
(November 2026) and incumbents against news reports.
Rules: I1, I2, I3, I4 (v1.16 traditional starts), I5 (V1–V3; v1.12 confederations; S30 Rus model), §3.2, §3.3, §3.3a (gaps,
dependency gaps), v1.7 (renaming), v1.9 (republics), A.3 (collective executives), and the S47 (Spain 1808–1813: a rival government
holding territory is not a gap), S51 (collective executives), S53 (founding regimes count from their first government) conventions.
Decisions are switches below (see notes/sessions/2026-11-07-S56-G09-B3.md). Values are the recommendations (proposed, not yet
approved).

Run from the repo root:  python changes/S56_G09_B3.py   then  python scripts/validate.py
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S56) -----------------------------------------------------------------------------------------
NOTES = True                  # D1: source and bilingual note on every B3 span; official and historiographic names; codes
KAAN_END = 909                # D2: 909 (circa) = last dated monuments of the Kaanul dynasty (Calakmul Stela 61, Dzibanche; Aj Took');
                              #     950 = keep. Mutal and Kaan starts marked circa
TOLTEC = 'c900'               # D3: 'c900' = tier B, start c. 900 (Tula Grande; first rulers of the narrative tradition), the
                              #     schematic Ixtlilxochitl reigns before 900 removed (I4 v1.16), end c. 1122 disputed;
                              #     'keep' = 510–1122 with all 14 rulers (tier A)
MAYAPAN_START = 1200          # D4: 1200 (circa) = Hunac Ceel's overthrow of Chichen Itza and the joint capital at Mayapan (tier B);
                              #     traditional start 987/1007 recorded as nominal (I4 v1.16); 1007 = keep (tier A)
PUREPECHA_END = 1530          # D5: 1530 = Tangáxuan II remained de facto ruler under nominal Spanish vassalage until Nuño de Guzmán
                              #     executed him (S30 Rus model); 1522 = ends at the submission to Cristóbal de Olid (I5 V3)
MEX_START = 1823              # D6a: 1823 = the Supreme Executive Power (1 April 1823; republic proclaimed 1 November 1823), the founding
                              #     regime (S53); 1824 = keep (constitution of 4 October 1824)
MEX_MERGE = True              # D6b: True = First Federal Republic, Centralist Republic and United Mexican States one polity (v1.9: a
                              #     republic continues through new constitutions and coups; as Korea 1948–); False = keep three
MEX_GAP = 'none'              # D6c: 'none' = no gap 1863–1867 (Juárez's government held Chihuahua and Paso del Norte throughout;
                              #     §3.3a, as Spain 1808–1813 and the Southern Ming); 'keep' = gap 1863–1867 (status quo)
SECOND_EMPIRE = 'keep'        # D7: 'keep' = Second Mexican Empire 1863–1867 kept; its I2 status (French client state) goes to the
                              #     2.14 consistency item with the Napoleonic clients; 'remove' = excluded now as a puppet state (I2)
FRCA_START = 1823             # D8: 1823 = absolute independence from Mexico (1 July 1823); the independence of September 1821 lasted
                              #     under four months before the annexation to the Mexican Empire (I3); 1821 = keep
LOS_ALTOS = 'remove'          # D9: 'remove' = a member state of the federation (1838–1840), reconquered by Guatemala in January 1840
                              #     while the federation still existed; the revival of 1848 lasted weeks (I1, I3); 'keep'
HND_START = 1838              # D10a: 1838 = Honduras left the federation (26 October) and declared independence (15 November 1838);
                              #     1839 = keep
CR_MERGE = True               # D10b: True = Free State of Costa Rica and Republic of Costa Rica one polity 1838–1948 (renaming and new
                              #     constitution, v1.7 and v1.9); False = keep separate
CR2_START = 1948              # D10c: 1948 = Founding Junta of the Second Republic (8 May 1948; S53 founding regime); 1949 = keep
YUC_GAP = True                # D11: True = dependency gap 1843–1846 (Yucatán rejoined Mexico under the conventions of December 1843,
                              #     keeping its own government; independence re-declared 1 January 1846); False = no gap
LINEAGES = True               # D12: Mexico (First Empire, republic, Second Empire), Costa Rica (Free State/First Republic, Second Republic)
RELATIONS = True              # D13

d = Data('.', session='S56')
W = 'enwiki'

MUT, KAAN, TOL, MAY, PUR, AZT = 'P00151', 'P00196', 'P00234', 'P00443', 'P00623', 'P00707'
USA, VT, TX, CSA, CAN = 'P00895', 'P00896', 'P00982', 'P01020', 'P01029'
ME1, FRCA, MX1, MXC, ALT, CRF, NIC, GTM, HND, YUC, SLV, MEX, CR1, ME2, PAN, CR2, BLZ = (
    'P00961', 'P00963', 'P00966', 'P00980', 'P00984', 'P00985', 'P00986', 'P00990', 'P00991', 'P00994', 'P00995', 'P00999',
    'P01002', 'P01023', 'P01052', 'P01140', 'P01282')
SPAIN, UK, COL = 'P00855', 'P00859', 'P01045'


def alive():
    return {p['polity_id'] for p in d.t['polities']}


def span(pid, n=1, **kw):
    if pid in alive():
        d.set_span(pid, n, source=W, **kw)


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


def ruler(pid, en, zh, a, b, title, role, why, **kw):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=a, end=b, source=W, reason=why, **kw)


def phase_named(pid, start, en, zh, why='phase renamed after a boundary change'):
    for p in d.phases(pid):
        if p['start'] == str(start):
            d.set_phase(p['phase_id'], name_en=en, name_zh=zh, source=W, reason=why)
            return p['phase_id']
    raise SystemExit(f'{pid}: no phase starting {start}')


def drop_first_phase(pid, why):
    """Remove the first phase of a polity (left as a one-year stub by a later start) and let the second phase begin at the span start."""
    ph = d.phases(pid)
    p, q = ph[0], ph[1]
    d._note('delete_row', p['phase_id'], f'phases: {json.dumps(p, ensure_ascii=False)} (stub after a later start; '
            f'{q["phase_id"]} now begins with the span). {why}', W)
    q['start'] = p['start']
    d.t['phases'].remove(p)
    d._drop_scope(p['phase_id'], 'phase stub removed')
    d._touch('phases')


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


def nm(pid, t, en, zh, a='', b='', **kw):
    if pid in alive():
        d.add_name(pid, t, en, zh, start=a, end=b, source=W, **kw)


def rel(a, b, t, start='', end='', en='', zh='', **kw):
    if a in alive() and b in alive():
        d.add_relation(a, b, t, start=start, end=end, source=W, note_en=en, note_zh=zh, **kw)


# ---- D2 Maya kingdoms ------------------------------------------------------------------------------------------------------------
span(MUT, start_precision='circa')
d.set_ruler(rid(MUT, 'Yax Ehb Xook', 90), start_precision='circa', source=W,
            reason='dynastic founder known from later dynastic counts; c. 90 (S56 D2)')
span(KAAN, start_precision='circa')
if KAAN_END != 950:
    span(KAAN, end=KAAN_END, end_precision='circa')
    d.set_ruler(rid(KAAN, 'Aj Took', 909), start_precision='circa', source=W,
                reason='last known Kaanul ruler (Calakmul Stela 61, c. 909); the span ends with him (S56 D2)')

# ---- D3 Toltec Empire --------------------------------------------------------------------------------------------------------------
if TOLTEC == 'c900':
    d.set_polity(TOL, evidence_tier='B', founder_en='', founder_zh='', source=W)
    for r in list(d.rulers(TOL)):
        if int(r['start']) < 875:
            d.delete_ruler(r['ruler_id'], source=W,
                           reason='known only from Ixtlilxochitl\'s schematic king list (52-year reigns); I4 v1.16: rulers known only '
                                  'from genealogy or legend are not entered (S56 D3)')
    span(TOL, start=900, start_precision='circa', end_precision='circa', certainty='disputed', drop_phases=True)
    drop_first_phase(TOL, 'start moved to c. 900 (S56 D3)')
    phase_named(TOL, 900, 'Tollan and Toltec Apex', '托兰与托尔特克鼎盛')
    d.set_ruler(rid(TOL, 'Meconetzin', 875), start=900, start_precision='circa', source=W, reason='clipped to the span (A.7; S56 D3)')
    for r in d.rulers(TOL):
        d.set_ruler(r['ruler_id'], certainty='disputed', source=W, reason='chronology of the narrative tradition (S56 D3)',
                    note_en=(r['note_en'] + ' ' if r['note_en'] else '') + 'Dates follow Ixtlilxochitl\'s chronology; the Annals of Cuauhtitlan differ (e.g. Topiltzin 923–947)',
                    note_zh=(r['note_zh'] + ' ' if r['note_zh'] else '') + '年代依伊斯特利尔索奇特尔之年表；《夸乌蒂特兰年鉴》所记不同（如托皮尔钦923—947年）')

# ---- D4 League of Mayapan ----------------------------------------------------------------------------------------------------------
if MAYAPAN_START != 1007:
    d.set_polity(MAY, evidence_tier='B', founder_en='Hunac Ceel', founder_zh='胡纳克·塞尔', source=W)
    span(MAY, start=MAYAPAN_START, start_precision='circa', certainty='disputed', drop_phases=True)
    drop_first_phase(MAY, 'start moved to c. 1200 (S56 D4)')
    phase_named(MAY, MAYAPAN_START, 'Mayapan Hegemony', '玛雅潘霸权')
    d.set_ruler(rid(MAY, 'Hunac Ceel', 1200), start_precision='circa', end_precision='circa', certainty='disputed', source=W,
                reason='Cocom leader who overthrew Chichen Itza (traditionally 1194) and founded the joint capital at Mayapan (S56 D4)')

# ---- D5 Purépecha Empire ----------------------------------------------------------------------------------------------------------
span(PUR, start_precision='circa')
d.set_ruler(rid(PUR, 'Tariácuri', 1300), start_precision='circa', source=W, reason='founder after the Relación de Michoacán, c. 1300')
if PUREPECHA_END != 1530:
    span(PUR, end=PUREPECHA_END)
    d.set_ruler(rid(PUR, 'Tangáxuan II', 1520), end=PUREPECHA_END, source=W, reason='clipped to the span (A.7; S56 D5)')

# ---- D7 Second Mexican Empire (before the Mexican merge, so that relations are not created for a removed polity) -----------------
if SECOND_EMPIRE == 'remove':
    d.remove_polity(ME2, reason_en='client state installed and sustained by the French intervention (French troops, French control of '
                    'customs); a puppet state under I2 (S56 D7 remove)',
                    reason_zh='由法国干涉扶植并维持之附庸国（法军驻守，法国控制海关）；依I2为傀儡国（S56 D7 remove）', source=W)

# ---- D6 the Mexican republic ----------------------------------------------------------------------------------------------------
if MEX_START != 1824:
    span(MX1, start=MEX_START)
if MEX_MERGE:
    d.merge(MEX, MX1, source=W, reason_en='v1.9: the Mexican republic continued through the change from the federal constitution of 1824 to '
            'the centralist Siete Leyes (1835–1836) and back to the federal order (1846–1847, Acta de Reformas): constituent acts of the same '
            'state and its congress, not a collapse and re-foundation (as the Republic of Korea, S20)',
            reason_zh='v1.9：墨西哥共和国历经自1824年联邦宪法至集权制《七部法》（1835—1836年）再回归联邦制（1846—1847年《改革法》）之变，均为同一国家及其国会之制宪行为，并非崩溃与重建（同大韩民国，S20）')
    d.merge(MEX, MXC, source=W, reason_en='v1.9: the Centralist Republic is a constitutional phase of the Mexican republic (S56 D6b)',
            reason_zh='v1.9：集权共和国为墨西哥共和国之一宪制阶段（S56 D6b）')
    d.join_spans(MEX, source=W, reason='one republic from 1823/1824 (S56 D6b)')
    d.delete_ruler(rid(MEX, 'José Mariano Salas', 1846), source=W, reason='same tenure as the other José Mariano Salas row (merged polities)') \
        if len([r for r in d.rulers(MEX) if r['name_en'] == 'José Mariano Salas']) > 1 else None
    d.set_polity(MEX, founder_en='Guadalupe Victoria', founder_zh='瓜达卢佩·维多利亚', present_day_codes='MEX;USA', source=W)
if MEX_GAP == 'none':
    if len(d.spans(MEX)) > 1:
        s2 = d.spans(MEX)[1]
        span(MEX, 1, end=s2['start'])
        span(MEX, 2, note_en='', note_zh='')
        d.join_spans(MEX, source=W, reason='no gap 1863–1867: the republican government of Juárez held territory throughout (§3.3a; S56 D6c)')
    add_phase_at(MEX, 1863, 'French Intervention', '法国干涉', 'the republic held the north (Chihuahua, Paso del Norte) during the intervention (S56 D6c)')
    a, b = rid(MEX, 'Benito Juárez', 1858), rid(MEX, 'Benito Juárez', 1867)
    d.set_ruler(a, end=1872, source=W, reason='president 1858–1872; his government continued in the north during the French intervention (S56 D6c)',
                note_en='President 1858–1872; his government held the north during the French intervention (1863–1867)',
                note_zh='1858—1872年任总统；法国干涉期间（1863—1867年）其政府据有北方')
    d.delete_ruler(b, source=W, reason='same tenure as ' + a + ' (gap closed, S56 D6c)')

# ---- D8 Federal Republic of Central America --------------------------------------------------------------------------------------
if FRCA_START != 1821:
    span(FRCA, start=FRCA_START, certainty='disputed')
    d.delete_ruler(rid(FRCA, 'Gabino Gaínza', 1821), source=W,
                   reason='head of the Guatemalan junta 1821–1822 and then captain general for the Mexican Empire; before the span (S56 D8)')
    d.set_polity(FRCA, founder_en='Manuel José Arce', founder_zh='曼努埃尔·何塞·阿尔塞', source=W)
for nme in ('Pedro Molina Mazariegos', 'Antonio Rivera Cabezas', 'Juan Vicente Villacorta Díaz'):
    d.delete_ruler(rid(FRCA, nme, 1823), source=W, reason='member of the collective executive (triumvirate) of 1823; collective executives '
                   'get no ruler rows (A.3, S51)')

# ---- D9 State of Los Altos ---------------------------------------------------------------------------------------------------------
if LOS_ALTOS == 'remove':
    d.remove_polity(ALT, reason_en='the sixth state of the Federal Republic of Central America (declared 2 February 1838, seated in the federal '
                    'congress 5 June 1838), reconquered by Guatemala in January 1840 while the federation still existed; the revival of August '
                    '1848 lasted weeks. A member state of a federal state, never de facto independent for a year (I1, I3; S56 D9)',
                    reason_zh='中美洲联邦共和国第六州（1838年2月2日宣布成立，1838年6月5日获联邦国会接纳），1840年1月联邦尚存时为危地马拉收复；1848年8月之复立仅数周。为联邦国家之成员州，从未事实独立满一年（I1、I3；S56 D9）',
                    source=W)

# ---- D10 Honduras and Costa Rica ------------------------------------------------------------------------------------------------
if HND_START != 1839:
    span(HND, start=HND_START)
    ruler(HND, 'José Lino Matute', '何塞·利诺·马图特', 1838, 1839, 'title.head_of_state', 'head_of_state',
          'Head of State from 12 November 1838 to 9 January 1839; Honduras declared independence on 15 November 1838',
          note_en='Head of State when Honduras declared independence', note_zh='洪都拉斯宣布独立时之国家元首')
if CR_MERGE:
    span(CRF, end=1848)
    d.set_ruler(rid(CRF, 'José María Alfaro Zamora', 1846), end=1847, source=W, reason='Head of State to May 1847')
    d.merge(CR1, CRF, source=W, reason_en='v1.7 and v1.9: the Free State of Costa Rica was renamed Republic of Costa Rica by its own government '
            '(31 August 1848), with the constitution of 1847 and its reform of 1848; the same state continued',
            reason_zh='v1.7与v1.9：哥斯达黎加自由邦由本国政府更名为哥斯达黎加共和国（1848年8月31日），伴随1847年宪法及1848年修订；同一国家延续')
    d.join_spans(CR1, source=W, reason='one state from 1838 (S56 D10b)')
    d.set_polity(CR1, founder_en='Braulio Carrillo Colina', founder_zh='布劳利奥·卡里略', source=W)
    d.set_ruler(rid(CR1, 'José María Castro Madriz', 1848), start=1847, source=W,
                reason='Head of State from May 1847; proclaimed the Republic on 31 August 1848 and was its first President (to 1849)',
                note_en='Head of State 1847–1848, President 1848–1849', note_zh='1847—1848年国家元首，1848—1849年总统')
if CR2_START != 1949:
    span(CR2, start=CR2_START)
    d.delete_ruler(rid(CR1, 'José Figueres Ferrer', 1948), source=W,
                   reason='President of the Founding Junta of the Second Republic from 8 May 1948; listed under the Second Republic (S56 D10c)')
    d.set_ruler(rid(CR2, 'José Figueres Ferrer', 1949), start=1948, title_id='title.president_of_government_junta', source=W,
                reason='President of the Founding Junta of the Second Republic, 8 May 1948 – 8 November 1949 (S56 D10c)')
    d.set_polity(CR2, founder_en='José Figueres Ferrer', founder_zh='何塞·菲格雷斯·费雷尔', source=W)

# ---- D11 Republic of Yucatán --------------------------------------------------------------------------------------------------------
if YUC_GAP:
    d.add_gap(YUC, last_year=1843, resume_year=1846, source=W, reason_en='reincorporated into Mexico under the conventions of 5/14 December '
              '1843, keeping its own government (dependency gap, §3.3a); independence re-declared on 1 January 1846',
              note_en='After a dependency gap (1843–1846: reincorporation into Mexico under the conventions of December 1843, with Yucatán keeping its own government, laws and revenue), the Legislative Assembly re-declared independence on 1 January 1846 after Mexico annulled the conventions. The same republic and its governors continued (§3.3a). Rejoined Mexico in 1848: the Caste War (1847) forced Yucatán to seek Mexican aid, and Barbachano decreed the reincorporation on 17 August 1848.',
              note_zh='经依附中断（1843—1846年：依1843年12月协定重新并入墨西哥，尤卡坦保留本地政府、法律与税收）后，墨西哥废止协定，立法议会于1846年1月1日再度宣布独立。同一共和国及其首长延续（§3.3a）。1848年重归墨西哥：种姓战争（1847年）迫使尤卡坦求援于墨西哥，巴尔巴查诺于1848年8月17日宣布重新并入。')
    d.set_ruler(rid(YUC, 'Santiago Méndez Ibarra', 1843), end=1843, source=W, reason='clipped to the span (A.7): dependency gap from December 1843 (S56 D11)')
    d.delete_ruler(rid(YUC, 'José Tiburcio López Constante', 1844), source=W,
                   reason='governor of the reincorporated department 1844–1846; rulers during a gap are not listed (§3.3a; S56 D11)')

# ---- D1 present-day codes ------------------------------------------------------------------------------------------------------------
if NOTES:
    d.set_polity(FRCA, present_day_codes='GTM;SLV;HND;NIC;CRI', source=W)
    d.set_polity(ME1, present_day_codes='MEX;USA;GTM;SLV;HND;NIC;CRI', source=W)
    if not MEX_MERGE:
        for pid in (MX1, MXC, MEX):
            d.set_polity(pid, present_day_codes='MEX;USA', source=W)
    d.set_polity(KAAN, present_day_codes='MEX;GTM', source=W)
    d.set_polity(MAY, present_day_codes='MEX', source=W)

# ---- D1 notes and names ----------------------------------------------------------------------------------------------------------
if NOTES:
    live = alive()
    span(MUT, note_en='Classic Maya kingdom of Tikal (emblem glyph Mutal). The dynasty counted its kings from Yax Ehb Xook (c. 90), known from later dynastic counts; contemporary inscriptions from the 4th century. Teotihuacan intervention (378, Siyaj K\'ahk\'); defeated by Kaan and Caracol (562), conquered by Kaan in 657 and recovered under Jasaw Chan K\'awiil I (695); vassalage within the Maya hegemonic system does not break the span (I5, S30 Rus model). Ends 869: last dated monument (Stela 11, Jasaw Chan K\'awiil II); the city was abandoned in the 10th century.',
         note_zh='古典期玛雅蒂卡尔王国（徽号穆塔尔）。王朝自亚什·埃布·肖克（约90年）起算世系，见于后世王统计数；4世纪起有同时代铭文。特奥蒂瓦坎干预（378年，西亚赫·卡克）；562年为卡安与卡拉科尔所败，657年为卡安征服，哈萨乌·昌·卡维尔一世时（695年）复振；玛雅霸权体系内之藩属不断其存续（I5，S30罗斯模式）。869年终：最后纪年碑（11号石碑，哈萨乌·昌·卡维尔二世）；城市于10世纪废弃。')
    nm(MUT, 'historiographic', 'Tikal', '蒂卡尔')
    kaan_end = ('Ends c. 909: the last dated monuments of the dynasty (Calakmul Stela 61, Aj Took\'; Dzibanche); the cities were abandoned in the 10th century.'
                if KAAN_END != 950 else 'Ends c. 950 with the abandonment of its cities (S56 D2 alternative; last dated monument c. 909).')
    kaan_zh = ('约909年终：王朝最后纪年碑（卡拉克穆尔61号石碑，阿赫·托克；济班切）；城市于10世纪废弃。'
               if KAAN_END != 950 else '约950年随城市废弃而终（S56 D2备选；最后纪年碑约909年）。')
    span(KAAN, note_en='Classic Maya kingdom of the Kaanul (Snake) dynasty, first seated at Dzibanche (5th–6th centuries; first contemporary rulers c. 400, Yuknoom Ch\'een I), from 635 at Calakmul under Yuknoom Ch\'een II. Hegemon of the lowlands after defeating Tikal (562, 657); its power broke after Tikal\'s victory of 695 and the defeat of 736. ' + kaan_end,
         note_zh='古典期玛雅卡安努尔（蛇）王朝之王国，初都济班切（5—6世纪；约400年起有同时代君主，尤克努姆·琴一世），635年起由尤克努姆·琴二世迁都卡拉克穆尔。两败蒂卡尔（562年、657年）后称霸低地；695年蒂卡尔之胜及736年之败后衰落。' + kaan_zh)
    nm(KAAN, 'historiographic', 'Snake Kingdom', '蛇王国')
    nm(KAAN, 'historiographic', 'Calakmul', '卡拉克穆尔', 635, KAAN_END)
    if TOLTEC == 'c900':
        span(TOL, note_en='Toltec state of Tollan (Tula, Hidalgo). Counted from c. 900, when Tula Grande was laid out and the city became the centre of a regional state (archaeology: Tollan phase c. 900–1150); the rulers come from the narrative tradition of the Aztec period (Annals of Cuauhtitlan, Ixtlilxochitl) and their dates are disputed. Tier B: later written tradition with archaeological support (I4). Traditional (nominal) start: 510 or 674 (Ixtlilxochitl\'s king list from Chalchiuhtlanetzin, with schematic 52-year reigns; the arrival at Tollan in 674); these rulers are not entered (I4 v1.16). Ends c. 1122 (disputed): Huemac abandoned Tollan and died at Chapultepec after famine and civil strife; archaeology dates the decline of Tula to c. 1150.',
             note_zh='托兰（伊达尔戈州图拉）之托尔特克国。约900年起算，是年图拉大城兴建，城市成为区域国家之中心（考古：托兰期约900—1150年）；君主出自阿兹特克时期之叙事传统（《夸乌蒂特兰年鉴》、伊斯特利尔索奇特尔），年代有争议。B级：后世文献传统并有考古佐证（I4）。传统（名义）起始：510年或674年（伊斯特利尔索奇特尔王表自查尔奇乌特拉内钦始，每王52年，系程式化纪年；674年抵托兰）；此等君主不予收录（I4 v1.16）。约1122年终（有争议）：饥荒与内乱后韦马克弃托兰，死于查普尔特佩克；考古定图拉衰落于约1150年。')
    else:
        span(TOL, note_en='Toltec state of Tollan (Tula, Hidalgo), dated after Ixtlilxochitl\'s king list (from Chalchiuhtlanetzin, 510; S56 D3 alternative). Ends 1122 (disputed) with the abandonment of Tollan under Huemac.',
             note_zh='托兰（伊达尔戈州图拉）之托尔特克国，年代依伊斯特利尔索奇特尔王表（自查尔奇乌特拉内钦，510年；S56 D3备选）。1122年（有争议）韦马克时弃托兰而终。')
    nm(TOL, 'historiographic', 'Tollan', '托兰')
    if MAYAPAN_START != 1007:
        span(MAY, note_en='Confederation of the northern Yucatec Maya lords with a joint capital at Mayapan (I5 v1.12: the lords resided at Mayapan and ruled jointly under the Cocom). Counted from c. 1200: Hunac Ceel of the Cocom overthrew Chichen Itza (traditionally 1194) and the lords founded the new capital; Xiu dominance at first, Cocom from c. 1300. Tier B: chronicle tradition (Books of Chilam Balam, Landa) with archaeological support (I4). Traditional (nominal) start: 987/1007, when Ah Mekat Tutul Xiu is said to have united Chichen Itza, Uxmal and Mayapan (doubted by modern scholarship). Ends 1441: Ah Xiu Xupan\'s revolt massacred the Cocom and Mayapan was sacked and abandoned; Yucatán broke up into about 17 kuchkabalob (by 1461).',
             note_zh='尤卡坦北部玛雅诸领主之联盟，共都玛雅潘（I5 v1.12：诸领主居于玛雅潘，在科科姆氏下共治）。约1200年起算：科科姆氏胡纳克·塞尔推翻奇琴伊察（传统定为1194年），诸领主营建新都；初由修氏主导，约1300年起科科姆氏主导。B级：编年传统（《契兰·巴兰之书》、兰达）并有考古佐证（I4）。传统（名义）起始：987/1007年，相传阿·梅卡特·图图尔·修联合奇琴伊察、乌斯马尔与玛雅潘（现代学界存疑）。1441年终：阿·修·修潘起事屠灭科科姆氏，玛雅潘遭洗劫并废弃；尤卡坦分裂为约17个库奇卡巴尔（至1461年）。')
    else:
        span(MAY, note_en='Confederation of Chichen Itza, Uxmal and Mayapan founded by Ah Mekat Tutul Xiu (987/1007, after the Books of Chilam Balam; S56 D4 alternative). Ends 1441 with the Xiu revolt and the fall of Mayapan.',
             note_zh='相传阿·梅卡特·图图尔·修建立之奇琴伊察、乌斯马尔与玛雅潘联盟（987/1007年，据《契兰·巴兰之书》；S56 D4备选）。1441年修氏起事、玛雅潘陷落而终。')
    pur_end = ('Tangáxuan II submitted to the Spaniards under Cristóbal de Olid (1522) and pledged vassalage (1525) but remained de facto ruler of his kingdom, which paid tribute to him and to Cortés (S30 Rus model: a vassal keeping its own ruler and administration continues). Ends 1530: Nuño de Guzmán had him tried and executed (14 February 1530) and Spanish rule replaced the kingdom.'
               if PUREPECHA_END == 1530 else
               'Ends 1522: Tangáxuan II submitted to the Spaniards under Cristóbal de Olid without a fight; Spain conducted its relations from then on (I5 V3). Nominally continued until 1530, when Nuño de Guzmán executed him.')
    pur_zh = ('唐加苏安二世于1522年向克里斯托瓦尔·德奥利德率领之西班牙人投降，1525年称臣，但仍为其王国之实际统治者，民众兼向其与科尔特斯纳贡（S30罗斯模式：保留本国君主与行政之藩属延续）。1530年终：努尼奥·德古斯曼审判并处死之（1530年2月14日），西班牙统治取代王国。'
              if PUREPECHA_END == 1530 else
              '1522年终：唐加苏安二世不战而降于克里斯托瓦尔·德奥利德率领之西班牙人；此后外事由西班牙掌握（I5 V3）。名义上延续至1530年努尼奥·德古斯曼处死之。')
    span(PUR, note_en='Tarascan state of the Purépecha around Lake Pátzcuaro, capital Tzintzuntzan; founded c. 1300 by Tariácuri (Relación de Michoacán). Defeated the Aztec Triple Alliance (1479). ' + pur_end,
         note_zh='帕茨夸罗湖周边普雷佩查人之塔拉斯坎国，都钦宗灿；约1300年由塔里亚库里建立（《米却肯纪事》）。1479年击败阿兹特克三方同盟。' + pur_zh)
    nm(PUR, 'historiographic', 'Tarascan State', '塔拉斯坎国')
    span(AZT, note_en='The Triple Alliance of Tenochtitlan, Texcoco and Tlacopan, formed in 1428 after the defeat of Tepanec Azcapotzalco; a confederation with joint conquests and tribute (I5 v1.12), led by the huey tlatoani of Tenochtitlan (the ruler rows). Tenochtitlan before 1428 (a Tepanec tributary) and the other members are Stage 7 candidates. Ends 1521: fall of Tenochtitlan to Cortés and his Tlaxcalan allies (13 August 1521).',
         note_zh='特诺奇蒂特兰、特斯科科与特拉科潘之三方同盟，1428年击败特帕内克之阿斯卡波察尔科后结成；共同征服并分享贡赋之联盟（I5 v1.12），以特诺奇蒂特兰之大特拉托阿尼为首（君主条目）。1428年前之特诺奇蒂特兰（特帕内克之纳贡者）及其他成员列为第七阶段候选。1521年终：特诺奇蒂特兰陷于科尔特斯及其特拉斯卡拉盟军（1521年8月13日）。')
    nm(AZT, 'historiographic', 'Triple Alliance', '三方同盟')
    nm(AZT, 'official', 'Ēxcān Tlahtōlōyān', '三城统治联盟', note_en='Nahuatl: "place of the three rulerships"', note_zh='纳瓦特尔语：“三统治者之地”')

    span(USA, note_en='Independence declared on 4 July 1776 by the Second Continental Congress, which governed and waged the war (S51: a declaration by a body that already governs starts the polity); recognised by Britain in the Treaty of Paris (1783). The Articles of Confederation (1781) and the Constitution (1789) are phases of one republic (v1.9). The Confederate States (1861–1865) are a separate polity; the Union government held its territory throughout the Civil War.',
         note_zh='1776年7月4日由第二届大陆会议宣布独立，该会议已执政并主持战争（S51：已执政之机构宣布独立即为政权之始）；1783年《巴黎和约》获英国承认。《邦联条例》（1781年）与宪法（1789年）为同一共和国之阶段（v1.9）。美利坚联盟国（1861—1865年）另立；内战期间联邦政府始终据有其领土。')
    nm(USA, 'official', 'United States of America', '美利坚合众国', 1776, '')
    span(VT, note_en='Independence declared on 15 January 1777 as New Connecticut, renamed Vermont in June 1777; constitution of July 1777. Governed by its Council of Safety and, from March 1778, by Governor Chittenden; unrecognised but de facto independent, with its own army, currency and diplomacy (negotiations with Britain, 1780–1783). Ends 1791: admitted to the United States as the fourteenth state (4 March 1791).',
         note_zh='1777年1月15日以“新康涅狄格”之名宣布独立，同年6月改称佛蒙特；1777年7月宪法。由安全委员会治理，1778年3月起由奇滕登任州长；未获承认但事实独立，自有军队、货币与外交（1780—1783年与英国谈判）。1791年终：作为第十四州加入美国（1791年3月4日）。')
    nm(VT, 'official', 'New Connecticut', '新康涅狄格', 1777, 1777)
    nm(VT, 'official', 'State of Vermont', '佛蒙特州', 1777, 1791)
    span(TX, note_en='Independence declared on 2 March 1836 and won at San Jacinto (21 April 1836); recognised by the United States, France and Britain. Ends 1846: annexed by the United States (statehood 29 December 1845; transfer of government 19 February 1846).',
         note_zh='1836年3月2日宣布独立，圣哈辛托之役（1836年4月21日）获胜；获美国、法国与英国承认。1846年终：并入美国（1845年12月29日建州，1846年2月19日移交政权）。')
    span(CSA, note_en='Formed in February 1861 by seceding states (Montgomery convention, 8 February; Davis inaugurated 18 February); held a large territory with its own government, army and revenue for four years (I1, I3), though no foreign state recognised it. Ends 1865: the surrender of its armies (April–May 1865) and the capture of Davis (10 May 1865).',
         note_zh='1861年2月由脱离联邦诸州组成（2月8日蒙哥马利大会；2月18日戴维斯就职）；以自有政府、军队与税收据有广大领土四年（I1、I3），虽无外国承认。1865年终：其军队投降（1865年4—5月），戴维斯被俘（1865年5月10日）。')
    span(CAN, note_en='Dominion formed by the British North America Act on 1 July 1867. Self-governing at home, but its foreign relations were conducted by Britain until the Balfour Declaration (1926) and the Statute of Westminster (1931): whether a dominion meets I2 before then is a consistency check deferred to 2.14 (dominions item); the start is kept at 1867 for now. Patriation of the constitution (1982) is a phase. Governor General Louise Arbour from 8 June 2026.',
         note_zh='1867年7月1日依《英属北美法》成立之自治领。内政自治，但外交至《贝尔福宣言》（1926年）与《威斯敏斯特法》（1931年）前由英国主持：自治领此前是否符合I2列为2.14一致性检查（自治领条目）；暂以1867年为始。1982年宪法本土化为阶段。2026年6月8日起路易丝·阿尔布尔任总督。')

    span(ME1, note_en='Independence by the Treaty of Córdoba and the Declaration of Independence (28 September 1821); Regency under Iturbide, who was proclaimed emperor Agustín I in May 1822. Central America was annexed in January 1822. Ends 1823: Agustín I abdicated (19 March 1823) and Congress abolished the empire (31 March 1823); monarchy → republic (R1).',
         note_zh='依《科尔多瓦条约》与独立宣言（1821年9月28日）独立；伊图尔比德主持摄政，1822年5月称帝为阿古斯丁一世。1822年1月兼并中美洲。1823年终：阿古斯丁一世退位（1823年3月19日），国会废除帝国（1823年3月31日）；君主制→共和制（R1）。')
    nm(ME1, 'historiographic', 'First Mexican Empire', '墨西哥第一帝国')
    mex_start = ('Founded with the Supreme Executive Power, a triumvirate appointed by Congress after the fall of the empire (1 April 1823; republic proclaimed 1 November 1823), the founding regime of the republic (S53); collective executive, so no ruler rows until Guadalupe Victoria (A.3). Federal constitution of 4 October 1824.'
                 if MEX_START == 1823 else 'Federal constitution of 4 October 1824 (the Supreme Executive Power of 1823–1824 is not counted; S56 D6a alternative).')
    mex_start_zh = ('始于帝国倾覆后国会任命之三人执政“最高行政权”（1823年4月1日；1823年11月1日宣布共和），为共和国之建国政权（S53）；集体执政，故瓜达卢佩·维多利亚之前无君主条目（A.3）。1824年10月4日联邦宪法。'
                    if MEX_START == 1823 else '1824年10月4日联邦宪法（1823—1824年之最高行政权不计；S56 D6a备选）。')
    gap_en = ('During the French intervention (1863–1867) Juárez\'s government held the north (San Luis Potosí, Saltillo, Monterrey, Chihuahua, Paso del Norte) and guerrilla forces held much of the south, so there is no gap (§3.3a; as Spain 1808–1813); the Second Mexican Empire is a separate polity.'
              if MEX_GAP == 'none' else 'Gap 1863–1867: the French intervention and the Second Mexican Empire (S56 D6c alternative).')
    gap_zh = ('法国干涉期间（1863—1867年）华雷斯政府据有北方（圣路易斯波托西、萨尔蒂约、蒙特雷、奇瓦瓦、北帕索），游击武装控制南方大片地区，故无中断（§3.3a；同西班牙1808—1813年）；墨西哥第二帝国另立。'
              if MEX_GAP == 'none' else '1863—1867年中断：法国干涉与墨西哥第二帝国（S56 D6c备选）。')
    if MEX_MERGE:
        span(MEX, note_en='The Mexican republic. ' + mex_start + ' One republic (v1.9) through the centralist Siete Leyes (1835–1836) and the Bases Orgánicas (1843), the restoration of the federal constitution (1846–1847), the Reform War (1858–1861), the Porfiriato, the Revolution (1910–1920) and the constitution of 1917: these are constituent acts and civil wars within the same state, not a collapse and re-foundation. Lost Texas (1836) and the north (1848; §3.2). ' + gap_en + ' Claudia Sheinbaum president since 2024.',
             note_zh='墨西哥共和国。' + mex_start_zh + '历经集权制《七部法》（1835—1836年）与《组织基本法》（1843年）、联邦宪法恢复（1846—1847年）、改革战争（1858—1861年）、波菲里奥时期、革命（1910—1920年）及1917年宪法，仍为同一共和国（v1.9）：均为同一国家内之制宪行为与内战，并非崩溃与重建。失去得克萨斯（1836年）与北部（1848年；§3.2）。' + gap_zh + '2024年起克劳迪娅·辛鲍姆任总统。')
        nm(MEX, 'historiographic', 'First Federal Republic', '第一联邦共和国', MEX_START, 1835)
        nm(MEX, 'historiographic', 'Centralist Republic', '集权共和国', 1835, 1846)
        nm(MEX, 'official', 'Mexican Republic', '墨西哥共和国', 1835, 1846, note_en='República Mexicana under the Siete Leyes and the Bases Orgánicas', note_zh='《七部法》与《组织基本法》下之国名')
        nm(MEX, 'historiographic', 'Porfiriato', '波菲里奥时期', 1876, 1911)
        nm(MEX, 'official', 'United Mexican States', '墨西哥合众国', 1824, 1835)
        nm(MEX, 'official', 'United Mexican States', '墨西哥合众国', 1846, '')
    else:
        span(MX1, note_en='First Federal Republic. ' + mex_start + ' Ends 1835: Congress declared itself constituent and replaced the federation with a centralist order (S12: numbered republics separate; S56 D6b alternative).',
             note_zh='第一联邦共和国。' + mex_start_zh + '1835年终：国会自任制宪会议，以集权制取代联邦（S12：编号共和国分立；S56 D6b备选）。')
        span(MXC, note_en='Centralist Republic under the Bases Constitucionales (1835), the Siete Leyes (1836) and the Bases Orgánicas (1843). Lost Texas (1836); Yucatán seceded (1841). Ends 1846: the federal constitution was restored.',
             note_zh='依《宪法基础》（1835年）、《七部法》（1836年）与《组织基本法》（1843年）之集权共和国。失去得克萨斯（1836年）；尤卡坦分离（1841年）。1846年终：恢复联邦宪法。')
        span(MEX, note_en='Second Federal Republic from the restoration of the federal constitution (1846). ' + gap_en,
             note_zh='自恢复联邦宪法（1846年）起之第二联邦共和国。' + gap_zh)
    if SECOND_EMPIRE == 'keep':
        span(ME2, note_en='Monarchy proclaimed by the Assembly of Notables (10 July 1863) under the French occupation, with a Regency until Maximilian of Habsburg accepted the throne (10 April 1864). A client state that depended on French troops and money; the United States and the Juárez government did not recognise it. Whether it passes I2 is checked at 2.14 with the Napoleonic client states; kept for now. Ends 1867: after the French withdrawal (1866–1867) Maximilian was captured at Querétaro and executed (19 June 1867).',
             note_zh='法国占领下由显贵会议宣布之君主国（1863年7月10日），摄政至哈布斯堡家族马克西米连接受帝位（1864年4月10日）。依赖法军与法国财政之附庸国；美国与华雷斯政府不予承认。是否符合I2留待2.14与拿破仑附庸国一并检查；暂予保留。1867年终：法军撤离（1866—1867年）后马克西米连于克雷塔罗被俘并处决（1867年6月19日）。')
        nm(ME2, 'historiographic', 'Second Mexican Empire', '墨西哥第二帝国')
    yuc_tail = '' if YUC_GAP else ' Yucatán rejoined Mexico under the conventions of December 1843 while keeping its own government, and re-declared independence on 1 January 1846; counted as continuous (S56 D11 alternative).'
    yuc_tail_zh = '' if YUC_GAP else '1843年12月依协定重归墨西哥而保留本地政府，1846年1月1日再度宣布独立；视为连续（S56 D11备选）。'
    span(YUC, 1, note_en='Independence declared on 16 March 1841 (Act of Independence of 1 October 1841) against the Centralist Republic, after the federalist revolt of 1840; constitution of 1841. Repelled Mexican invasions (1842–1843).' + yuc_tail,
         note_zh='1840年联邦派起事后，于1841年3月16日宣布脱离集权共和国独立（1841年10月1日独立法案）；1841年宪法。击退墨西哥入侵（1842—1843年）。' + yuc_tail_zh)

    span(FRCA, note_en=('United Provinces of Central America from the declaration of absolute independence (1 July 1823) by the National Constituent Assembly, after the Mexican annexation (1822–1823); Federal Republic under the constitution of 22 November 1824. The independence of 15 September 1821 lasted under four months before the annexation (I3): nominal start 1821. Collective executives of 1823–1825 have no ruler rows (A.3). ' if FRCA_START == 1823 else
                            'Independence from Spain on 15 September 1821 (S56 D8 alternative); annexed by the Mexican Empire 1822–1823; Federal Republic under the constitution of 1824. ')
         + 'Civil wars 1826–1829 and 1838–1840; the states seceded from 1838 (Nicaragua, Honduras, Costa Rica 1838; Guatemala 17 April 1839). Ends 1841 (disputed: the federal mandate lapsed in February 1839 and Morazán was defeated in March 1840); El Salvador, the last federal state, declared its independence on 30 January 1841.',
         note_zh=('1822—1823年并入墨西哥之后，国民制宪会议宣布完全独立（1823年7月1日），称中美洲联合省；依1824年11月22日宪法为联邦共和国。1821年9月15日之独立未满四个月即遭兼并（I3）：名义起始1821年。1823—1825年集体执政不列君主条目（A.3）。' if FRCA_START == 1823 else
                  '1821年9月15日脱离西班牙独立（S56 D8备选）；1822—1823年并入墨西哥帝国；依1824年宪法为联邦共和国。')
         + '1826—1829年与1838—1840年内战；1838年起各州相继脱离（尼加拉瓜、洪都拉斯、哥斯达黎加1838年；危地马拉1839年4月17日）。1841年终（有争议：联邦任期于1839年2月届满，莫拉桑于1840年3月战败）；最后之联邦州萨尔瓦多于1841年1月30日宣布独立。')
    nm(FRCA, 'official', 'United Provinces of Central America', '中美洲联合省', FRCA_START, 1824)
    nm(FRCA, 'official', 'Federal Republic of Central America', '中美洲联邦共和国', 1824, 1841)
    if LOS_ALTOS == 'keep':
        span(ALT, note_en='Sixth state of the Federal Republic of Central America, declared on 2 February 1838 at Quetzaltenango and seated in the federal congress (5 June 1838); reconquered by Guatemala under Carrera in January 1840 (kept as a borderline case, S56 D9 alternative).',
             note_zh='中美洲联邦共和国第六州，1838年2月2日于克萨尔特南戈宣布成立，获联邦国会接纳（1838年6月5日）；1840年1月为卡雷拉率危地马拉军收复（作为边缘个案保留，S56 D9备选）。')
    span(NIC, note_en='Left the federation on 30 April 1838 (constituent assembly). One republic (v1.9) through the civil wars and William Walker\'s filibuster presidency (1856–1857), the US military presence (1912–1933; national governments continued, so no gap), the Somoza era (1936–1979), the Sandinista revolution (1979; not a communist party-state under v1.14: the constitution of 1987 kept party pluralism) and the reform of 2025 that made Daniel Ortega and Rosario Murillo co-presidents.',
         note_zh='1838年4月30日（制宪会议）脱离联邦。历经内战与威廉·沃克之冒险者总统任期（1856—1857年）、美军驻留（1912—1933年；本国政府延续，故无中断）、索摩查时期（1936—1979年）、桑地诺革命（1979年；依v1.14不属共产党党国：1987年宪法保留多党制）以及2025年使丹尼尔·奥尔特加与罗萨里奥·穆里略同任联合总统之修宪，仍为同一共和国（v1.9）。')
    span(GTM, note_en='Left the federation by Carrera\'s decree of 17 April 1839; Republic of Guatemala proclaimed on 21 March 1847 (renaming, v1.7). Reabsorbed Los Altos (1840). One republic (v1.9) through the liberal revolution of 1871, the revolution of 1944, the coup of 1954, the civil war (1960–1996) and the constitution of 1985. Bernardo Arévalo president since 2024.',
         note_zh='依卡雷拉1839年4月17日之法令脱离联邦；1847年3月21日宣布为危地马拉共和国（更名，v1.7）。1840年收复洛斯阿尔托斯。历经1871年自由派革命、1944年革命、1954年政变、内战（1960—1996年）及1985年宪法，仍为同一共和国（v1.9）。2024年起贝尔纳多·阿雷瓦洛任总统。')
    nm(GTM, 'official', 'State of Guatemala', '危地马拉国', 1839, 1847)
    nm(GTM, 'official', 'Republic of Guatemala', '危地马拉共和国', 1847, '')
    span(HND, note_en=('Left the federation on 26 October 1838 and declared independence on 15 November 1838; constitution of January 1839. ' if HND_START == 1838 else
                       'Counted from the constitution of January 1839 (S56 D10a alternative; independence declared 15 November 1838). ')
         + 'One republic (v1.9) through the coups of the 20th century, the constitution of 1982 and the crisis of 2009. Nasry Asfura president since 27 January 2026.',
         note_zh=('1838年10月26日脱离联邦，1838年11月15日宣布独立；1839年1月宪法。' if HND_START == 1838 else
                  '自1839年1月宪法起算（S56 D10a备选；1838年11月15日宣布独立）。')
         + '历经20世纪诸政变、1982年宪法及2009年危机，仍为同一共和国（v1.9）。2026年1月27日起纳斯里·阿斯夫拉任总统。')
    span(SLV, note_en='The last federal state: declared its independence on 30 January 1841 (constitution of 18 February 1841). One republic (v1.9) through the military governments (1931–1979), the juntas of 1979–1982 (collective executives, no ruler rows: A.3), the civil war (1980–1992) and the constitution of 1983. Nayib Bukele president since 2019 (re-elected 2024).',
         note_zh='最后之联邦州：1841年1月30日宣布独立（1841年2月18日宪法）。历经军政府（1931—1979年）、1979—1982年诸执政委员会（集体执政，不列君主条目：A.3）、内战（1980—1992年）及1983年宪法，仍为同一共和国（v1.9）。2019年起纳伊布·布克尔任总统（2024年连任）。')
    cr_end = ' Ends 1948: the civil war (March–April 1948) overthrew the government of Teodoro Picado; the Founding Junta of the Second Republic took power (8 May 1948), suspended the constitution of 1871 and abolished the army.'
    cr_end_zh = '1948年终：内战（1948年3—4月）推翻特奥多罗·皮卡多政府；第二共和国创建委员会掌权（1948年5月8日），中止1871年宪法并废除军队。'
    if CR_MERGE:
        span(CR1, note_en='Left the federation on 14 November 1838 (Braulio Carrillo) as the Free State of Costa Rica; the Republic of Costa Rica was proclaimed by the same government on 31 August 1848 (renaming with the constitution of 1847 as reformed in 1848: v1.7, v1.9). One republic through the coups of the 19th century, the constitution of 1871 and the Tinoco regime (1917–1919).' + cr_end,
             note_zh='1838年11月14日（布劳利奥·卡里略）以哥斯达黎加自由邦之名脱离联邦；1848年8月31日同一政府宣布为哥斯达黎加共和国（随1847年宪法及1848年修订而更名：v1.7、v1.9）。历经19世纪诸政变、1871年宪法及蒂诺科政权（1917—1919年），仍为同一共和国。' + cr_end_zh)
        nm(CR1, 'official', 'Free State of Costa Rica', '哥斯达黎加自由邦', 1838, 1848)
        nm(CR1, 'official', 'Republic of Costa Rica', '哥斯达黎加共和国', 1848, 1948)
    else:
        span(CRF, note_en='Left the federation on 14 November 1838 (Braulio Carrillo). Ends 1848: the Republic of Costa Rica was proclaimed (S56 D10b alternative: kept separate).',
             note_zh='1838年11月14日（布劳利奥·卡里略）脱离联邦。1848年终：宣布为哥斯达黎加共和国（S56 D10b备选：分立）。')
        span(CR1, note_en='Republic proclaimed on 31 August 1848 by José María Castro Madriz.' + cr_end,
             note_zh='1848年8月31日何塞·玛丽亚·卡斯特罗·马德里斯宣布共和。' + cr_end_zh)
    span(CR2, note_en=('Founded by the Founding Junta of the Second Republic under José Figueres (8 May 1948 – 8 November 1949), which governed by decree, abolished the army and had the constitution of 7 November 1949 drafted; counted from the junta, the founding regime (S53). ' if CR2_START == 1948 else
                       'Counted from the constitution of 7 November 1949 and the handover to Otilio Ulate (S56 D10c alternative; Founding Junta from May 1948). ')
         + 'Historiography numbers it the Second Republic: an armed overthrow followed by a re-founded constitutional order (§3.3 criterion 4). Laura Fernández president since 8 May 2026.',
         note_zh=('由何塞·菲格雷斯领导之第二共和国创建委员会建立（1948年5月8日—1949年11月8日），以法令治国，废除军队，主持起草1949年11月7日宪法；自该委员会即建国政权起算（S53）。' if CR2_START == 1948 else
                  '自1949年11月7日宪法及向奥蒂利奥·乌拉特移交政权起算（S56 D10c备选；创建委员会始于1948年5月）。')
         + '史学称第二共和国：武装推翻后重建宪政秩序（§3.3第4条）。2026年5月8日起劳拉·费尔南德斯任总统。')
    nm(CR2, 'historiographic', 'Second Republic', '第二共和国')
    span(PAN, note_en='Independence from Colombia on 3 November 1903, secured by the United States, which received the Canal Zone (Hay–Bunau-Varilla Treaty). Article 136 of the constitution of 1904 allowed US intervention until the Hull–Alfaro Treaty (1936, ratified 1939): whether this protectorate clause fails I2 is checked at 2.14 together with Cuba\'s Platt Amendment (B4). One republic (v1.9) through the coup of 1968, the Torrijos and Noriega regimes and the US invasion of 1989. Canal transferred to Panama on 31 December 1999. José Raúl Mulino president since 2024.',
         note_zh='1903年11月3日在美国支持下脱离哥伦比亚独立，美国获运河区（《海－布诺－瓦里亚条约》）。1904年宪法第136条准许美国干预，至《赫尔－阿尔法罗条约》（1936年签订，1939年批准）方止：此保护条款是否违反I2留待2.14与古巴《普拉特修正案》（B4）一并检查。历经1968年政变、托里霍斯与诺列加政权及1989年美国入侵，仍为同一共和国（v1.9）。1999年12月31日运河移交巴拿马。2024年起何塞·劳尔·穆利诺任总统。')
    span(BLZ, note_en='Independence from Britain on 21 September 1981 as a Commonwealth realm (formerly British Honduras); Guatemala\'s territorial claim continued. Johnny Briceño prime minister since 2020 (re-elected 2025).',
         note_zh='1981年9月21日脱离英国独立，为英联邦王国（原英属洪都拉斯）；危地马拉之领土主张延续。2020年起约翰尼·布里塞尼奥任总理（2025年连任）。')

# ---- D12 lineages ----------------------------------------------------------------------------------------------------------------
if LINEAGES:
    live = alive()
    mex = [p for p in (ME1, MX1, MXC, MEX, ME2) if p in live]
    d.add_lineage('Mexico', '墨西哥', mex, source=W,
                  note_en='Independent Mexico: First Empire, the republic and the Second Empire (a rival regime during the French intervention)',
                  note_zh='独立后之墨西哥：第一帝国、共和国与第二帝国（法国干涉期间之对立政权）')
    cr = [p for p in (CRF, CR1, CR2) if p in live]
    d.add_lineage('Costa Rica', '哥斯达黎加', cr, source=W,
                  note_en='First Republic (from the Free State, 1838) and Second Republic (1948)', note_zh='第一共和国（自1838年自由邦起）与第二共和国（1948年）')

# ---- D13 relations ----------------------------------------------------------------------------------------------------------------
if RELATIONS:
    live = alive()
    rep_first = MEX if MEX_MERGE else MX1
    rep_1836 = MEX if MEX_MERGE else MXC
    rel(USA, UK, 'split_from', 1776, en='Declaration of Independence, 4 July 1776', zh='1776年7月4日独立宣言')
    rel(VT, USA, 'merged_into', 1791, en='admitted as the fourteenth state', zh='作为第十四州加入')
    rel(TX, rep_1836, 'split_from', 1836, en='Texas Revolution', zh='得克萨斯革命')
    rel(TX, USA, 'merged_into', 1846, en='annexation (statehood 29 December 1845)', zh='兼并（1845年12月29日建州）')
    rel(CSA, USA, 'split_from', 1861, en='secession of the southern states', zh='南方诸州脱离联邦')
    rel(CSA, USA, 'merged_into', 1865, en='defeat in the Civil War', zh='内战战败')
    rel(ME1, SPAIN, 'split_from', 1821, en='Treaty of Córdoba and Declaration of Independence', zh='《科尔多瓦条约》与独立宣言')
    rel(ME1, rep_first, 'succeeded_by', 1823, en='abdication of Agustín I; Supreme Executive Power', zh='阿古斯丁一世退位；最高行政权')
    if FRCA_START == 1823:
        rel(FRCA, ME1, 'split_from', 1823, en='declaration of absolute independence, 1 July 1823', zh='1823年7月1日宣布完全独立')
    else:
        rel(FRCA, SPAIN, 'split_from', 1821, en='Act of Independence of Central America', zh='中美洲独立法案')
    if not MEX_MERGE:
        rel(MX1, MXC, 'succeeded_by', 1835, en='centralist order (Bases Constitucionales)', zh='集权制（《宪法基础》）')
        rel(MXC, MEX, 'succeeded_by', 1846, en='federal constitution restored', zh='恢复联邦宪法')
    rel(YUC, rep_1836, 'split_from', 1841, en='independence from the Centralist Republic', zh='脱离集权共和国独立')
    rel(YUC, MEX, 'merged_into', 1848, en='reincorporation decreed by Barbachano, 17 August 1848', zh='1848年8月17日巴尔巴查诺宣布重新并入')
    if MEX_GAP == 'keep' and SECOND_EMPIRE == 'keep':
        rel(MEX, ME2, 'succeeded_by', 1863, en='French intervention', zh='法国干涉')
    for pid, yr, en, zh in ((NIC, 1838, 'left the federation, 30 April 1838', '1838年4月30日脱离联邦'),
                            (HND, HND_START, 'left the federation, 26 October 1838', '1838年10月26日脱离联邦'),
                            (CRF if not CR_MERGE else CR1, 1838, 'left the federation, 14 November 1838', '1838年11月14日脱离联邦'),
                            (GTM, 1839, 'left the federation, 17 April 1839', '1839年4月17日脱离联邦'),
                            (SLV, 1841, 'declared independence, 30 January 1841', '1841年1月30日宣布独立')):
        rel(pid, FRCA, 'split_from', yr, en=en, zh=zh)
    if LOS_ALTOS == 'keep':
        rel(ALT, FRCA, 'member_of', 1838, 1840, en='sixth state of the federation', zh='联邦第六州')
        rel(ALT, GTM, 'merged_into', 1840, en='reconquered by Carrera', zh='为卡雷拉收复')
    if not CR_MERGE:
        rel(CRF, CR1, 'succeeded_by', 1848, en='Republic proclaimed', zh='宣布共和')
    rel(CR1, CR2, 'succeeded_by', CR2_START, en='civil war of 1948; Founding Junta', zh='1948年内战；创建委员会')
    rel(PAN, COL, 'split_from', 1903, en='independence, 3 November 1903', zh='1903年11月3日独立')

d.save()
