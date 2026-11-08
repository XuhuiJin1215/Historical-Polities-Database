"""S51 — (standards v1.18: nominal-start labels) Stage 2.11, regional pass G08 West, North and Central Europe, batch B3: polities starting 1500–1799 (11 sheet rows).

The Dutch Republic, the Duchy and Kingdom of Prussia, the Polish–Lithuanian Commonwealth, the electorates of Bavaria and
Brunswick-Lüneburg, Liechtenstein, the Kingdom of Great Britain, the First French Republic, the Batavian and Helvetic Republics,
plus the Old Swiss Confederacy (missing from the data) and the personal unions of the period. Spans checked against English Wikipedia.
Rules: I1/I3 (de facto independence, proclamation), I5 with the HRE significance filter and the v1.12 confederation rule,
v1.7 (title changes), v1.15 personal unions (§3.2), §3.3/§3.3a (gaps), the S47 convention (a ruler in exile without his territory
makes a gap), v1.9 (republics).
Decisions are switches below (see notes/sessions/2026-11-07-S51-G08-B3.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S51_G08_B3.py   then  python scripts/validate.py
"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S51) -----------------------------------------------------------------------------------------
NOTES = True                  # D1: source and bilingual note on every B3 span; names; codes; founders; small fixes
DUTCH_START = 1581            # D2: 1581 = Act of Abjuration (declaration of independence; the States General already held the
                              #     government, army and treaties, I3); the search for a sovereign 1581–1587 (Anjou, Leicester) is
                              #     a phase; 1588 = keep (Instruction of 12 April 1588, formal republic); 1579 = Union of Utrecht
PRUSSIA = 'merge'             # D3: 'merge' = Duchy of Prussia (1525) + Kingdom of Prussia (1701) one polity (v1.7: coronation of
                              #     Frederick I is a change of title by the same state and house, as Bohemia, Hungary, Serbia);
                              #     Polish fief to 1657 kept under I5 (own army, coinage, diet and foreign affairs; as the Teutonic
                              #     Order 1466–1525); 'separate' = status quo
BAVARIA_GAP = True            # D4: True = gap 1704–1714 (Austrian occupation after Blenheim, Treaty of Ilbersheim; elector in exile,
                              #     imperial ban 1706; restored by the Treaty of Baden 1714; S47 convention); the occupations of
                              #     1742 and 1743–1744 in an ongoing war stay inside the span; False = no gap
HANOVER_END = 1803            # D5: 1803 = Convention of Artlenburg (Hanoverian army disbanded, French occupation); whether the
                              #     Kingdom of Hanover (1814) continues the electorate is B4's question; 1807 = keep
LIECHTENSTEIN_START = 1806    # D6: 1806 = sovereign on joining the Confederation of the Rhine (12 July 1806); before that an
                              #     Imperial principality that fails the HRE significance filter (no electoral vote, no royal
                              #     title); 1719 = keep
SWISS = 1291                  # D7: add the Old Swiss Confederacy (I5 v1.12: the standards' own example of a confederation polity):
                              #     1291 = Federal Charter (Wikipedia infobox 1291–1798); 1499 = de facto independence from the
                              #     Empire (Treaty of Basel); None = not added now (Stage 7)
UNIONS = True                 # D8: Great Britain–Hanover, Sweden–Poland (Sigismund), France–Poland (Henry of Valois),
                              #     Saxony–Poland (Augustus II and III)
RELATIONS = True              # D9

d = Data('.', session='S51')
W = 'enwiki'

DUT, BAT, GB, FR1, HEL = 'P00812', 'P00905', 'P00859', 'P00904', 'P00910'
PRU, KPR, PLC, BAV, BRL, LIE = 'P00780', 'P00856', 'P00804', 'P00823', 'P00852', 'P00869'
ENG, SCO, FRA, UK, EMP1, HOL = 'P00487', 'P00341', 'P00339', 'P00914', 'P00920', 'P00925'
POL, LIT, SWE, SAX, HAN = 'P00430', 'P00584', 'P00432', 'P00659', 'P00945'
B3 = [DUT, BAT, GB, FR1, HEL, PRU, KPR, PLC, BAV, BRL, LIE]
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



# ---- D1 small fixes -------------------------------------------------------------------------------------------------------
if NOTES:
    d.set_polity(FR1, founder_en='', founder_zh='', source=W)      # proclaimed by the National Convention, not by Robespierre
    d.set_polity(BAT, founder_en='', founder_zh='', source=W)      # Schimmelpenninck was its last head (1805), not its founder
    d.set_polity(BRL, name_en='Electorate of Brunswick-Lüneburg', source=W)
    for p in d.phases(PRU):
        if p['name_en'].startswith('Brandenburg-prussia'):
            d.set_phase(p['phase_id'], name_en='Brandenburg-Prussia Personal Union and Consolidation', name_zh='勃兰登堡-普鲁士共主邦联与巩固',
                        source=W, reason='capitalisation')

# ---- D2 Dutch Republic ------------------------------------------------------------------------------------------------------
if DUTCH_START < 1588:
    span(DUT, start=DUTCH_START)
    old = d.phases(DUT)[0]
    old_note = old['note_en']
    q = add_phase_at(DUT, 1588, old['name_en'], '起义巩固与商业崛起', 'the States General assumed sovereignty (Instruction of 12 April 1588)')
    d.set_phase(q, note_en=old_note, source=W, reason='the phase note belongs to the 1588 phase')
    d.set_phase(old['phase_id'], name_en='Revolt and the Search for a Sovereign', name_zh='起义与寻求君主', note_en='', source=W,
                reason='Anjou (1581–1583) and Leicester (1585–1587) before the republic was formalised')
    d.set_polity(DUT, founder_en='William I', founder_zh='威廉一世', source=W)
    king(DUT, 'William I', '威廉一世', DUTCH_START, 1584, role='head_of_state', title='title.stadtholder',
         alt_name_en='William the Silent', alt_name_zh='沉默者威廉', why='stadtholder of Holland and Zeeland, leader of the Revolt',
         note_en='Prince of Orange; stadtholder of Holland and Zeeland from 1572; assassinated at Delft (1584)',
         note_zh='奥兰治亲王；1572年起任荷兰与泽兰执政；1584年于代尔夫特遇刺')
    king(DUT, 'Paulus Buys', '保卢斯·比斯', DUTCH_START, 1585, role='head_of_government', title='title.grand_pensionary',
         why='Land\'s Advocate of Holland (Wikipedia infobox 1581–1585)', note_en='Land\'s Advocate of Holland',
         note_zh='荷兰省法律顾问')
else:
    prune(DUT, 'the republic dated from 1588')

# ---- D3 Prussia ------------------------------------------------------------------------------------------------------------
if PRUSSIA == 'merge':
    d.merge(PRU, KPR, source=W,
            reason_en='Frederick III, Elector of Brandenburg and Duke of Prussia, crowned himself King in Prussia (1701): a change of '
                      'title by the same state and house (v1.7), as Bohemia, Hungary and Serbia',
            reason_zh='勃兰登堡选帝侯兼普鲁士公爵腓特烈三世自加冕为“在普鲁士的国王”（1701年）：同一国家与王室之称号变更（v1.7），同波希米亚、匈牙利、塞尔维亚')
    d.join_spans(PRU, source=W, reason='one polity across the coronation of 1701 (v1.7)')
    d.set_polity(PRU, name_en='Kingdom of Prussia', name_zh='普鲁士王国', present_day_codes='DEU;POL;RUS;LTU', source=W)

# ---- D4 Bavaria ------------------------------------------------------------------------------------------------------------
if BAVARIA_GAP:
    split_row(BAV, 'Maximilian II Emanuel', 1679, 1704, 1714,
              'Bavaria under Austrian occupation 1704–1714; Max Emanuel restored by the Treaty of Baden (1714)')
    d.add_gap(BAV, last_year=1704, resume_year=1714, source=W,
              reason_en='Austrian occupation after Blenheim (Treaty of Ilbersheim); the elector in exile and under the imperial ban')
    phase_named(BAV, 1714, 'Restoration and Electoral Consolidation', '复位与选侯国巩固')

# ---- D5 Brunswick-Lüneburg ---------------------------------------------------------------------------------------------------
if HANOVER_END != 1807:
    span(BRL, end=HANOVER_END)
    d.set_ruler(rid(BRL, 'George III', 1760), end=HANOVER_END, source=W,
                reason='the electorate was occupied and its army disbanded (Convention of Artlenburg, 1803)',
                note_en='King of Great Britain; refused to recognise the Convention of Artlenburg',
                note_zh='兼大不列颠国王；拒不承认阿尔滕堡协定')

# ---- D6 Liechtenstein --------------------------------------------------------------------------------------------------------
if LIECHTENSTEIN_START != 1719:
    span(LIE, start=LIECHTENSTEIN_START, drop_phases=True)
    prune(LIE, 'an Imperial principality before 1806 (HRE significance filter)')
    phase_named(LIE, LIECHTENSTEIN_START, 'Rhine and German Confederations', '莱茵邦联与德意志邦联时期')
    d.set_phase(d.phases(LIE)[0]['phase_id'], note_en='Sovereign member of the Confederation of the Rhine and the German Confederation; '
                'customs union with Austria from 1852.', source=W, reason='the old note (mediatisation) does not fit a sovereign state')

# ---- D7 Old Swiss Confederacy ------------------------------------------------------------------------------------------------
if SWISS:
    s0 = SWISS
    ph = []
    if s0 < 1516:
        ph.append({'name_en': 'Growth of the Confederacy', 'name_zh': '邦联扩张', 'start': s0, 'end': 1515})
    ph += [{'name_en': 'Reformation and Confessional Division', 'name_zh': '宗教改革与教派分裂', 'start': max(s0, 1516), 'end': 1647},
           {'name_en': 'Ancien Régime', 'name_zh': '旧制度时期', 'start': 1648, 'end': 1798}]
    rc = rating_copy(HEL)
    sw = d.add_polity(fields={'name_en': 'Old Swiss Confederacy', 'name_zh': '旧瑞士邦联', 'region_id': 'reg.central_europe',
                              'present_day_codes': 'CHE', 'evidence_tier': 'A'},
                      spans=[{'start': s0, 'end': 1798, 'source': W}], phases=ph,
                      ratings={**rc, 'method': 'manual', 'note_en': 'Copied from P00910; re-rate in Stage 3',
                               'note_zh': '暂录自P00910；第三阶段重评'},
                      source=W, reason_en='a confederation with a standing diet, joint wars and treaties (I5 v1.12); missing from the data')
    NEW['swiss'] = sw

# ---- D8 personal unions ------------------------------------------------------------------------------------------------------
live = alive()
if UNIONS:
    prl = PRU if PRUSSIA == 'merge' else KPR
    d.add_union('Great Britain and Hanover', '大不列颠—汉诺威联合',
                [(GB, 1714, 1800), (UK, 1801, 1837), (BRL, 1714, HANOVER_END), (HAN, 1814, 1837)], source=W,
                note_en='George I, Elector of Brunswick-Lüneburg, succeeded Queen Anne (1714); his successors were kings of Great Britain '
                        '(from 1801 of the United Kingdom) and electors, from 1814 kings, of Hanover, which kept its own government and '
                        'law. Interrupted by the French occupation (1803–1813); ended when Victoria succeeded in Britain and Ernest '
                        'Augustus in Hanover under Salic law (1837).',
                note_zh='不伦瑞克-吕讷堡选帝侯格奥尔格（乔治一世）继安妮女王之位（1714年）；其后继者为大不列颠（1801年起为联合王国）国王兼汉诺威选帝侯（1814年起为国王），'
                        '汉诺威保有本国政府与法律。法国占领期间中断（1803—1813年）；1837年维多利亚继英国王位，恩斯特·奥古斯特依萨利克法继汉诺威王位，联合遂告终。')
    d.add_union('Sweden and Poland (Sigismund III)', '瑞典—波兰联合（西吉斯蒙德三世）', [(SWE, 1592, 1599), (PLC, 1592, 1599)], source=W,
                note_en='Sigismund III Vasa, elected king of Poland (1587), inherited Sweden from his father John III (1592); the Riksdag '
                        'deposed him (1599) and his uncle Charles IX took the Swedish throne.',
                note_zh='齐格蒙特三世·瓦萨1587年当选波兰国王，1592年继其父约翰三世之瑞典王位；1599年瑞典议会将其废黜，其叔卡尔九世继位。')
    d.add_union('France and Poland (Henry of Valois)', '法兰西—波兰联合（瓦卢瓦的亨利）', [(FRA, 1574, 1575), (PLC, 1574, 1575)], source=W,
                note_en='Henry of Valois, elected king of Poland (1573), inherited France as Henry III (30 May 1574) and left Kraków in '
                        'June; the Polish throne was declared vacant (1575).',
                note_zh='瓦卢瓦的亨利1573年当选波兰国王，1574年5月30日继法国王位为亨利三世，6月离开克拉科夫；1575年波兰王位被宣布空缺。')
    d.add_union('Saxony and Poland (Wettin)', '萨克森—波兰联合（韦廷王朝）',
                [(SAX, 1697, 1706), (SAX, 1709, 1763), (PLC, 1697, 1706), (PLC, 1709, 1763)], source=W,
                note_en='Frederick Augustus I, Elector of Saxony, was elected king of Poland as Augustus II (1697); deposed in favour of '
                        'Stanisław Leszczyński (Altranstädt, 1706), he returned after Poltava (1709). His son Augustus III held both '
                        '(1733/1734–1763).',
                note_zh='萨克森选帝侯腓特烈·奥古斯都一世1697年当选波兰国王为奥古斯都二世；1706年（阿尔特兰施泰特）被废，由斯坦尼斯瓦夫·莱什琴斯基继位，'
                        '波尔塔瓦战役（1709年）后复位。其子奥古斯都三世兼领两国（1733/1734—1763年）。')

# ---- D9 relations ------------------------------------------------------------------------------------------------------------
live = alive()
if RELATIONS:
    def rel(a, b, t, s='', e='', **kw):
        if a in live and b in live:
            d.add_relation(a, b, t, start=s, end=e, source=W, **kw)
    rel(DUT, BAT, 'succeeded_by', 1795, note_en='Batavian Revolution', note_zh='巴达维亚革命')
    rel(BAT, HOL, 'succeeded_by', 1806)
    rel(ENG, GB, 'merged_into', 1707, note_en='Acts of Union 1707', note_zh='1707年联合法令')
    rel(SCO, GB, 'merged_into', 1707, note_en='Acts of Union 1707', note_zh='1707年联合法令')
    rel(GB, UK, 'succeeded_by', 1801, note_en='Acts of Union 1800 (union with Ireland, in force 1 January 1801)', note_zh='1800年联合法令（与爱尔兰合并，1801年1月1日生效）')
    rel(FRA, FR1, 'succeeded_by', 1792)
    rel(FR1, EMP1, 'succeeded_by', 1804)
    rel(LIT, PLC, 'merged_into', 1569, note_en='Union of Lublin', note_zh='卢布林联合')
    prl = PRU
    rel(prl, POL, 'vassal_of', 1525, 1569, note_en='Treaty of Kraków; Prussian Homage', note_zh='克拉科夫条约；普鲁士臣服礼')
    rel(prl, PLC, 'vassal_of', 1569, 1657, note_en='Treaty of Wehlau (1657) ended the Polish suzerainty', note_zh='韦劳条约（1657年）终止波兰宗主权')
    if PRUSSIA == 'separate':
        rel(PRU, KPR, 'succeeded_by', 1701)
    if 'swiss' in NEW:
        rel(NEW['swiss'], HEL, 'succeeded_by', 1798, note_en='French invasion', note_zh='法国入侵')

# ---- D1 notes, names, codes --------------------------------------------------------------------------------------------------
GAPS = {   # (polity, resume year): (cause en, cause zh, rest en, rest zh)
    (BAV, 1714): ('Austrian occupation after Blenheim (Treaty of Ilbersheim, 1704); the elector in exile in the Netherlands and under '
                  'the imperial ban (1706)', '布伦海姆战役后奥地利占领（1704年伊尔贝斯海姆条约）；选帝侯流亡尼德兰并遭帝国禁令（1706年）',
                  'the Treaty of Baden (1714) restored Max Emanuel (§3.3: the same house and title, 10 years).',
                  '巴登条约（1714年）使马克西米利安·埃马努埃尔复位（§3.3：同一王室与称号，相隔10年）。'),
}
_dut = {
    1581: ('The northern provinces of the Habsburg Netherlands, allied in the Union of Utrecht (1579), renounced Philip II in the Act of '
           'Abjuration (26 July 1581), their declaration of independence. The States General already held the government, army and '
           'treaties (I3). They offered the sovereignty to Francis of Anjou (1581–1583), Henry III of France and Elizabeth I, accepted '
           'Leicester as governor-general (1585–1587), and then assumed it themselves (Instruction of 12 April 1588): the formal republic '
           'is a phase of the same state.',
           '哈布斯堡尼德兰北部诸省于乌得勒支同盟（1579年）结盟后，以《誓绝法案》（1581年7月26日）宣布脱离腓力二世，是为独立宣言。联省议会已掌政府、军队与缔约（I3）。'
           '诸省先后将主权奉予安茹的弗朗索瓦（1581—1583年）、法王亨利三世与伊丽莎白一世，接受莱斯特为总督（1585—1587年），终由联省议会自掌主权（1588年4月12日训令）：'
           '正式共和国为同一国家之阶段。'),
    1579: ('The northern provinces of the Habsburg Netherlands formed the Union of Utrecht (23 January 1579) with a common States General, '
           'army and treasury, and renounced Philip II in the Act of Abjuration (1581). They offered the sovereignty to Francis of Anjou, '
           'Henry III of France and Elizabeth I, accepted Leicester as governor-general (1585–1587), and then assumed it themselves '
           '(Instruction of 12 April 1588).',
           '哈布斯堡尼德兰北部诸省结成乌得勒支同盟（1579年1月23日），设共同之议会、军队与财政，并以《誓绝法案》（1581年）宣布脱离腓力二世。诸省先后将主权奉予安茹的弗朗索瓦、'
           '法王亨利三世与伊丽莎白一世，接受莱斯特为总督（1585—1587年），终由联省议会自掌主权（1588年4月12日训令）。'),
    1588: ('The provinces of the Union of Utrecht (1579) renounced Philip II in the Act of Abjuration (1581); after Anjou and Leicester the '
           'States General assumed the sovereignty themselves (Instruction of 12 April 1588), from which the republic is dated.',
           '乌得勒支同盟（1579年）诸省以《誓绝法案》（1581年）宣布脱离腓力二世；经安茹与莱斯特之后，联省议会自掌主权（1588年4月12日训令），共和国自此起算。'),
}
NOTE = {
    DUT: (_dut[DUTCH_START][0] + ' Independence was recognised by Spain at Münster (1648). Stadtholderless periods 1650–1672 and 1702–1747.',
          _dut[DUTCH_START][1] + '1648年明斯特和约中西班牙承认其独立。1650—1672年与1702—1747年为无执政时期。',
          'Ends 1795: the Batavian Revolution, backed by the French army, drove out Stadtholder William V and proclaimed the Batavian Republic.',
          '1795年终：巴达维亚革命在法军支持下驱逐执政威廉五世，建立巴达维亚共和国。'),
    BAT: ('Proclaimed in the Batavian Revolution (19 January 1795) with the French army; the Treaty of The Hague (1795) bound it to France '
          'and to pay for a French occupying army. Constitutions of 1798, 1801 (Batavian Commonwealth) and 1805 (Grand Pensionary '
          'Schimmelpenninck). A French client state: its inclusion under I2 is reviewed at 2.14 with the other sister republics. Its '
          'collective executives (National Assembly 1796–1798, Executive Directory 1798–1801, Staatsbewind 1801–1805) are not entered as '
          'rulers (A.3).',
          '巴达维亚革命（1795年1月19日）中在法军支持下成立；海牙条约（1795年）使其从属法国并负担法国驻军。先后有1798年、1801年（巴达维亚联邦）与1805年（大议长斯希梅尔彭宁克）宪法。'
          '为法国附庸国：其是否符合I2，于2.14与其他姊妹共和国一并复核。其集体执政机构（1796—1798年国民议会、1798—1801年执行督政府、1801—1805年国务府）不录为统治者（A.3）。',
          'Ends 1806: Napoleon made it the Kingdom of Holland for his brother Louis.', '1806年终：拿破仑将其改为荷兰王国，由其弟路易为王。'),
    GB: ('The Acts of Union united the kingdoms of England and Scotland into one kingdom with one Parliament (1 May 1707; a formal union, '
         '§3.2). From 1714 its Hanoverian kings were also electors of Brunswick-Lüneburg (personal union).',
         '联合法令将英格兰与苏格兰两王国合为一国，设单一议会（1707年5月1日；正式联合，§3.2）。1714年起其汉诺威王朝国王兼任不伦瑞克-吕讷堡选帝侯（共主邦联）。',
         'Ends 1800: the Acts of Union 1800 united it with the Kingdom of Ireland as the United Kingdom (1 January 1801, R1).',
         '1800年终：1800年联合法令使其与爱尔兰王国合为联合王国（1801年1月1日，R1）。'),
    FR1: ('The National Convention abolished the monarchy (21 September 1792) and proclaimed the Republic (22 September). Governed by the '
          'Convention and its committees (1792–1795; no single head of state, A.3), the Directory (1795–1799) and the Consulate (1799–1804).',
          '国民公会废除君主制（1792年9月21日）并宣布成立共和国（9月22日）。先后由国民公会及其委员会（1792—1795年；无单一国家元首，A.3）、督政府（1795—1799年）与执政府（1799—1804年）统治。',
          'Ends 1804: the Senate proclaimed Napoleon Emperor of the French (18 May 1804; R1).', '1804年终：元老院宣布拿破仑为法国人的皇帝（1804年5月18日；R1）。'),
    HEL: ('Proclaimed at Aarau (12 April 1798) after the French invasion overthrew the Old Swiss Confederacy: a unitary republic under a '
          'Directory on the French model, from 1801 under a Landammann. A French client state: its inclusion under I2 is reviewed at 2.14 '
          'with the other sister republics. The Valais was detached as a separate republic (1802).',
          '法国入侵推翻旧瑞士邦联后于阿劳宣布成立（1798年4月12日）：仿法国之督政府体制之单一制共和国，1801年起由国务总理（兰达曼）主政。为法国附庸国：其是否符合I2，'
          '于2.14与其他姊妹共和国一并复核。瓦莱另立为共和国（1802年）。',
          'Ends 1803: Napoleon\'s Act of Mediation restored a confederation of cantons.', '1803年终：拿破仑之《调停法》恢复各州邦联。'),
    PLC: ('The Union of Lublin (1 July 1569) merged the Kingdom of Poland and the Grand Duchy of Lithuania into one state with a common '
          'elected king and Sejm (a formal union, §3.2); each kept its own army, treasury and law. Free elections of the king from 1573. '
          'Rival kings: Stanisław Leszczyński (1704–1709, 1733–1736).',
          '卢布林联合（1569年7月1日）将波兰王国与立陶宛大公国合为一国，共戴一位选举产生之国王并设共同议会（正式联合，§3.2）；两国各保军队、财政与法律。1573年起国王由自由选举产生。'
          '对立国王：斯坦尼斯瓦夫·莱什琴斯基（1704—1709年、1733—1736年）。',
          'Ends 1795: the Third Partition divided the rest of the Commonwealth among Russia, Prussia and Austria; Stanisław II Augustus '
          'abdicated (25 November 1795).', '1795年终：第三次瓜分将联邦余土分予俄国、普鲁士与奥地利；斯坦尼斯瓦夫二世·奥古斯都退位（1795年11月25日）。'),
    BAV: ('Duke Maximilian I received the electoral dignity of the Palatinate (25 February 1623) in the Thirty Years\' War, confirmed at '
          'Westphalia (1648); the entry starts with it (HRE significance filter, §2 I5). Nominal start: 1180 (Otto of Wittelsbach invested with the Duchy of Bavaria; HRE significance filter). Karl Albrecht was Emperor Charles VII (1742–1745) '
          'while Austria occupied Bavaria in the war (1742, 1743–1744; not a gap). The Palatine Wittelsbachs inherited Bavaria in 1777 '
          '(Karl Theodor; the same house, §3.2).',
          '马克西米利安一世公爵于三十年战争中获授普法尔茨之选帝侯资格（1623年2月25日），经威斯特伐利亚和约（1648年）确认；本条目自此起算（神圣罗马帝国重要性筛选，§2 I5）。名义起始：1180年（维特尔斯巴赫的奥托受封巴伐利亚公国；神圣罗马帝国重要性筛选）。'
          '卡尔·阿尔布雷希特为皇帝查理七世（1742—1745年），其间巴伐利亚于战争中为奥地利所占（1742年、1743—1744年；不作中断）。1777年普法尔茨维特尔斯巴赫家族继承巴伐利亚'
          '（卡尔·特奥多尔；同一王室，§3.2）。',
          'Ends 1806: Maximilian IV Joseph took the title King of Bavaria (1 January 1806); whether the kingdom continues the electorate '
          '(v1.7) is decided in B4.', '1806年终：马克西米利安四世·约瑟夫称巴伐利亚国王（1806年1月1日）；王国是否延续选侯国（v1.7）于B4裁定。'),
    BRL: ('Ernest Augustus of Brunswick-Lüneburg (Calenberg) received the ninth electoral dignity (1692; admitted to the electoral '
          'college 1708); the entry starts with it (HRE significance filter). Nominal start: 1235 (Duchy of Brunswick-Lüneburg created for Otto the Child; the electorate was formed from its Calenberg and Celle lines; HRE significance filter). Celle was inherited in 1705. From 1714 its electors were kings '
          'of Great Britain (personal union) and governed through a ministry in Hanover. Known as the Electorate of Hanover.',
          '不伦瑞克-吕讷堡（卡伦贝格）之恩斯特·奥古斯特获授第九个选帝侯资格（1692年；1708年获准加入选帝侯团）；本条目自此起算（神圣罗马帝国重要性筛选）。名义起始：1235年（为“孩童”奥托设立不伦瑞克-吕讷堡公国；选侯国由其卡伦贝格与策勒两支合成；神圣罗马帝国重要性筛选）。1705年继承策勒。'
          '1714年起其选帝侯兼任大不列颠国王（共主邦联），经汉诺威之内阁施政。通称汉诺威选侯国。',
          'Ends 1803: France occupied the electorate and the Convention of Artlenburg disbanded its army (5 July 1803); Prussia held it in '
          '1806, and it was divided between the Kingdom of Westphalia (1807) and France (1810). Restored in 1813 and raised to the Kingdom '
          'of Hanover (1814); whether the kingdom continues the electorate is decided in B4.' if HANOVER_END == 1803 else
          'Ends 1807: annexed to the Kingdom of Westphalia after the French (1803–1805) and Prussian (1806) occupations.',
          '1803年终：法国占领选侯国，阿尔滕堡协定解散其军队（1803年7月5日）；1806年为普鲁士所据，后分属威斯特伐利亚王国（1807年）与法国（1810年）。1813年复国，1814年升为汉诺威王国；'
          '王国是否延续选侯国于B4裁定。' if HANOVER_END == 1803 else '1807年终：经法国（1803—1805年）与普鲁士（1806年）占领后并入威斯特伐利亚王国。'),
    LIE: (('Emperor Charles VI united the lordships of Vaduz and Schellenberg as the Imperial Principality of Liechtenstein for Anton '
           'Florian (23 January 1719). As a small member of the Holy Roman Empire without an electoral vote or royal title it is not counted '
           'before 1806 (HRE significance filter, §2 I5); its princes lived in Vienna and did not visit it until 1842. Nominal start: 1719 (Imperial principality; HRE significance filter). '
           'Sovereign as a member of the Confederation of the Rhine (12 July 1806), then of the German Confederation (1815–1866); customs '
           'union with Austria (1852–1919) and with Switzerland (from 1923).') if LIECHTENSTEIN_START == 1806 else
          ('Emperor Charles VI united the lordships of Vaduz and Schellenberg as the Imperial Principality of Liechtenstein for Anton '
           'Florian (23 January 1719). Sovereign as a member of the Confederation of the Rhine (1806), then of the German Confederation '
           '(1815–1866).'),
          ('皇帝查理六世将瓦杜兹与舍伦贝格两领地合为列支敦士登帝国亲王国，授予安东·弗洛里安（1719年1月23日）。作为既无选帝侯票亦无王号之神圣罗马帝国小邦，1806年前不予计入'
           '（神圣罗马帝国重要性筛选，§2 I5）；其亲王居于维也纳，至1842年始亲临其地。名义起始：1719年（帝国亲王国；神圣罗马帝国重要性筛选）。1806年7月12日加入莱茵邦联而获主权，后为德意志邦联成员（1815—1866年）；'
           '与奥地利（1852—1919年）及瑞士（1923年起）结成关税同盟。') if LIECHTENSTEIN_START == 1806 else
          '皇帝查理六世将瓦杜兹与舍伦贝格两领地合为列支敦士登帝国亲王国，授予安东·弗洛里安（1719年1月23日）。1806年加入莱茵邦联而获主权，后为德意志邦联成员（1815—1866年）。'),
}
_pru_en = ('Albert of Brandenburg-Ansbach, the last grand master of the Teutonic Order in Prussia, secularised the order\'s state and did '
           'homage to Sigismund I as hereditary Duke of Prussia (Treaty of Kraków, 1525). The duchy was a Polish fief until the Treaty of '
           'Wehlau (1657) but kept its own army, coinage, diet and much of its foreign policy (I5, as the Teutonic Order 1466–1525). From '
           '1618 it was held by the electors of Brandenburg (Brandenburg-Prussia; Brandenburg has no entry of its own).')
_pru_zh = ('条顿骑士团普鲁士末任大团长勃兰登堡-安斯巴赫的阿尔布雷希特将骑士团国世俗化，向西吉斯蒙德一世行臣服礼，受封世袭普鲁士公爵（1525年克拉科夫条约）。公国至韦劳条约（1657年）'
           '为波兰封地，但保有本国军队、铸币、等级议会与大部分外交（I5，同1466—1525年之条顿骑士团）。1618年起由勃兰登堡选帝侯兼领（勃兰登堡-普鲁士；勃兰登堡未另立条目）。')
if PRUSSIA == 'merge':
    NOTE[PRU] = (_pru_en + ' Elector Frederick III crowned himself King in Prussia at Königsberg (18 January 1701): a change of title by the '
                 'same state and house (v1.7); King of Prussia from 1772.',
                 _pru_zh + '选帝侯腓特烈三世于柯尼斯堡自加冕为“在普鲁士的国王”（1701年1月18日）：同一国家与王室之称号变更（v1.7）；1772年起称“普鲁士国王”。',
                 'Ends 1871: Prussia became a member state of the German Empire; it remained a kingdom within the Empire until 1918.',
                 '1871年终：普鲁士成为德意志帝国之成员邦；作为帝国内之王国延续至1918年。')
else:
    NOTE[PRU] = (_pru_en, _pru_zh, 'Ends 1701: Elector Frederick III crowned himself King in Prussia.', '1701年终：选帝侯腓特烈三世自加冕为“在普鲁士的国王”。')
    NOTE[KPR] = ('Elector Frederick III of Brandenburg, Duke of Prussia, crowned himself King in Prussia at Königsberg (18 January 1701); '
                 'King of Prussia from 1772.', '勃兰登堡选帝侯兼普鲁士公爵腓特烈三世于柯尼斯堡自加冕为“在普鲁士的国王”（1701年1月18日）；1772年起称“普鲁士国王”。',
                 'Ends 1871: Prussia became a member state of the German Empire.', '1871年终：普鲁士成为德意志帝国之成员邦。')
if 'swiss' in NEW:
    _sw0 = ('The valley communities of Uri, Schwyz and Unterwalden concluded the Federal Charter (August 1291), the traditional founding '
            'document. ' if SWISS == 1291 else
            'Dated from the Treaty of Basel (1499), after which the Confederacy was de facto independent of the Empire. Traditional '
            '(nominal) start: the Federal Charter of Uri, Schwyz and Unterwalden (1291). ')
    _sw0z = ('乌里、施维茨与翁特瓦尔登诸谷地社区订立《联邦宪章》（1291年8月），为传统之建国文献。' if SWISS == 1291 else
             '自巴塞尔条约（1499年）起算，此后邦联事实上独立于帝国。传统（名义）起始：乌里、施维茨与翁特瓦尔登之《联邦宪章》（1291年）。')
    NOTE[NEW['swiss']] = (_sw0 + 'Joined by Lucerne, Zurich, Glarus, Zug and Bern (1332–1353) and by thirteen cantons by 1513, with allied '
                          'associates. A confederation with a standing diet (Tagsatzung), joint wars and treaties (I5 v1.12): it defeated the '
                          'Habsburgs (Morgarten 1315, Sempach 1386) and Burgundy (1474–1477), was de facto independent of the Empire after '
                          'the Swabian War (1499) and formally at Westphalia (1648). No head of state; no rulers are entered (A.3).',
                          _sw0z + '卢塞恩、苏黎世、格拉鲁斯、楚格与伯尔尼相继加入（1332—1353年），至1513年共十三州，另有盟邦。设常设议会（联邦议会）、共同作战与缔约之邦联（I5 v1.12）：'
                          '击败哈布斯堡家族（1315年莫尔加滕、1386年森帕赫）与勃艮第（1474—1477年），施瓦本战争（1499年）后事实上独立于帝国，威斯特伐利亚和约（1648年）正式独立。'
                          '无国家元首；不录统治者（A.3）。',
                          'Ends 1798: the French invasion overthrew it and the Helvetic Republic was proclaimed.',
                          '1798年终：法国入侵推翻邦联，海尔维第共和国成立。')

if NOTES:
    live = alive()
    for pid, base in NOTE.items():
        if pid not in live:
            continue
        sp = d.spans(pid)
        e_en, e_zh = (base[2], base[3]) if len(base) == 4 else ('', '')
        for s in sp:
            n = int(s['span_no'])
            if n == 1:
                en, zh = base[0], base[1]
            else:
                a = d.spans(pid)[n - 2]['end']
                c = GAPS.get((pid, int(s['start'])))
                if not c:
                    raise SystemExit(f'{pid}: no gap note for span {n} ({s["start"]})')
                en = f'After a gap ({a}–{s["start"]}: {c[0]}), {c[2]}'
                zh = f'经中断（{a}—{s["start"]}年：{c[1]}）后，{c[3]}'
            if n == len(sp) and e_en:
                en, zh = (en + ' ' + e_en).strip(), zh + e_zh
            span(pid, n, note_en=en, note_zh=zh)
    for pid in [p for p in B3 + list(NEW.values()) if p in live]:
        for s in d.spans(pid):
            if s['source'] != W:
                span(pid, int(s['span_no']))

    def nm(pid, t, en, zh, a='', b='', **kw):
        if pid in live:
            d.add_name(pid, t, en, zh, start=a, end=b, source=W, **kw)
    nm(DUT, 'official', 'Republic of the Seven United Netherlands', '七省联合共和国', 1588, 1795)
    nm(DUT, 'conventional', 'United Provinces', '联省')
    nm(BAT, 'official', 'Batavian Republic', '巴达维亚共和国', 1795, 1801)
    nm(BAT, 'official', 'Batavian Commonwealth', '巴达维亚联邦', 1801, 1806, note_en='Bataafs Gemenebest', note_zh='荷兰语 Bataafs Gemenebest')
    nm(FR1, 'official', 'French Republic', '法兰西共和国')
    nm(PLC, 'official', 'Crown of the Kingdom of Poland and the Grand Duchy of Lithuania', '波兰王国王冠与立陶宛大公国')
    nm(PLC, 'alternative', 'Commonwealth of Both Nations', '两国联邦', note_en='Rzeczpospolita Obojga Narodów', note_zh='波兰语 Rzeczpospolita Obojga Narodów')
    nm(BRL, 'conventional', 'Electorate of Hanover', '汉诺威选侯国')
    if PRUSSIA == 'merge':
        nm(PRU, 'official', 'Duchy of Prussia', '普鲁士公国', 1525, 1701)
        nm(PRU, 'official', 'Kingdom of Prussia', '普鲁士王国', 1701, 1871)
        nm(PRU, 'historiographic', 'Brandenburg-Prussia', '勃兰登堡-普鲁士', 1618, 1701)
    else:
        nm(PRU, 'historiographic', 'Brandenburg-Prussia', '勃兰登堡-普鲁士', 1618, 1701)
    if 'swiss' in NEW:
        nm(NEW['swiss'], 'official', 'Swiss Confederacy', '瑞士邦联', note_en='Eidgenossenschaft', note_zh='德语 Eidgenossenschaft')
    CODES = {PLC: 'POL;LTU;BLR;UKR;LVA;RUS'}
    if PRUSSIA == 'separate':
        CODES[PRU] = 'RUS;POL;LTU'
        d.set_polity(PRU, name_zh='普鲁士公国', source=W)
    for pid, c in CODES.items():
        if pid in live:
            d.set_polity(pid, present_day_codes=c, source=W)

# Nominal-start label for filter-cut starts (standards v1.18, S51): Saxony (S50 note) gets the same label
if NOTES:
    s = d.spans(SAX)[0]
    en_ins, zh_ins = (' Nominal start: 1296 (Duchy of Saxe-Wittenberg formed in the partition of the Ascanian Duchy of Saxony; '
                      'HRE significance filter).', '名义起始：1296年（阿斯坎尼家族萨克森公国分治而成萨克森-维滕贝格公国；神圣罗马帝国重要性筛选）。')
    if 'Nominal start' not in s['note_en']:
        en = s['note_en'].replace('(1356; significance filter).', '(1356; significance filter).' + en_ins, 1)
        zh = s['note_zh'].replace('（1356年；重要性筛选）。', '（1356年；重要性筛选）。' + zh_ins, 1)
        assert en != s['note_en'] and zh != s['note_zh']
        d.set_span(SAX, 1, note_en=en, note_zh=zh, source=s['source'] or W)

d.save()
print('S51 done; polities:', len(d.t['polities']), 'unions:', len(d.t['unions']))
