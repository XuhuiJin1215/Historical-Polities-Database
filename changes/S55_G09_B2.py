"""S55 — Stage 2.12, regional pass G09 East Europe and the Americas, batch B2: East Europe from 1500 (14 sheet rows) and the end of
the merged Russian state (P00600, 1263–1917).

Kalmyk Khanate, Russian SFSR, the three Baltic first republics, the USSR, the Baltic second republics, Ukraine, Belarus, Moldova,
Transnistria, the Russian Federation. Spans checked against English Wikipedia and news reports (incumbents, November 2026).
Rules: I1, I2, I3, I5 (V1, V3), §3.2, §3.3 (criterion 5), v1.9 (republics), v1.14 (communist party-states, with the S53 convention:
the end comes with the constitutional deletion of the leading role; a remainder under about a year is a phase), R1/v1.19 (formal
union), the S48 convention (a member republic that becomes independent when a union dissolves is new), the S51 convention
(a declaration by a body that already governs starts the polity) and the S52 convention (a member ends when it joins a federal state).
Decisions are switches below (see notes/sessions/2026-11-07-S55-G09-B2.md). Values are the approved choices (Xuhui, S55: all recommendations approved; D5 changed on review to 'phase' with standards v1.20).

Run from the repo root:  python changes/S55_G09_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S55) -----------------------------------------------------------------------------------------
NOTES = True                  # D1: source and bilingual note on every B2 span; official and historiographic names; incumbents (D11)
KALMYK_END = 1724             # D2: 1724 = after Ayuka's death Russia made the succession an appointment (viceroy Tseren Donduk,
                              #     installed by the governor of Astrakhan; the oath restricted external contacts: V1, V3);
                              #     nominally continued to 1771. 1771 = keep (Russian choice among Ayuka's heirs read as investiture)
KALMYK_START = 1630           # D2: 1630 (circa) = arrival of the Torghut on the lower Volga (Wikipedia); 1633 = keep
RUSSIA_1917 = 'stage7'        # D3: 'stage7' = Russian Empire ends 1917; the Provisional Government / Russian Republic (March–November
                              #     1917, about 8 months) fails I3 and goes to the Stage 7 list; 'add' = add it as a polity (1917–1917)
SOVIET_RUSSIA = 'separate'    # D4: 'separate' = RSFSR 1917–1922 ends when it joins the USSR (S52: a member ends when it joins a federal
                              #     state; R1: the Union Treaty founded a new federal state); 'merge' = one Soviet state 1917–1991
USSR_1990 = 'phase'           # D5 (changed on review, standards v1.20): 'split' = the USSR ends 1990 (Article 6 rewritten on 14 March 1990: v1.14 (1), as Czechoslovakia
                              #     1989, Poland 1989, Bulgaria 1990); the Union of 1990–1991 (21 months, more than a year) is a new
                              #     polity, as the ČSFR; 'phase' = USSR to 1991, 1990–1991 its final phase (v1.20: the state was not
                              #     re-founded; as the GDR)
RF_START = 1991               # D6: 1991 = independence and renaming (12/25 December 1991); 1992 = keep
LT_START = 1990               # D7: 1990 = Act of Re-Establishment by the governing Supreme Council (11 March 1990; S51 convention);
                              #     1991 = from Soviet recognition (6 September 1991), as Estonia and Latvia (I1 strictly)
BALTIC = True                 # D8: first and second republics stay separate (§3.3 criterion 5: 51 years), linked by restoration_of
LINEAGES = 'with_soviet'      # D9: 'with_soviet' = Russia lineage incl. the RSFSR and USSR (the Russian Federation is the USSR's
                              #     continuator) + Lithuania, Estonia, Latvia; 'soviet_separate' = a separate Soviet Union lineage;
                              #     'baltic_only' = no Russian lineage
RELATIONS = True              # D10
INCUMBENTS = True             # D11: Estonia (Madise from Oct 2026), Latvia (Kulbergs from May 2026), Lithuania (Sinkevičius from
                              #     Jul 2026), Moldova (Tofan from Jul 2026)

d = Data('.', session='S55')
W = 'enwiki'

KAL, RUS, RSF, EE1, LV1, LT1, SU = 'P00827', 'P00600', 'P01068', 'P01076', 'P01077', 'P01078', 'P01087'
LT2, PMR, BY, EE2, LV2, MD, UA, RF = 'P01300', 'P01308', 'P01312', 'P01314', 'P01316', 'P01317', 'P01325', 'P01335'
GDL, FIN = 'P00584', 'P01069'
GEO, ARM, AZE, KAZ, KGZ, TJK, UZB, TKM = 'P01306', 'P01310', 'P01311', 'P01315', 'P01307', 'P01322', 'P01323', 'P01324'
NEW = {}


def alive():
    return {p['polity_id'] for p in d.t['polities']}


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


def trim_end(pid, year, why):
    for r in list(d.rulers(pid)):
        if r['end'] and d._end(r['end']) > year:
            if int(r['start']) >= year and not (int(r['start']) == year == d._end(r['end'])):
                d.delete_ruler(r['ruler_id'], source=W, reason=why)
            else:
                d.set_ruler(r['ruler_id'], end=year, source=W, reason='clipped to the span (A.7). ' + why)


def ruler(pid, en, zh, a, b, title, role, why, **kw):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=a, end=b, source=W, reason=why, **kw)


def join_rows(pid, name, first_start, second_start, why):
    a, b = rid(pid, name, first_start), rid(pid, name, second_start)
    end = next(r['end'] for r in d.t['rulers'] if r['ruler_id'] == b)
    d.set_ruler(a, end=end, source=W, reason=why)
    d.delete_ruler(b, source=W, reason='same tenure as ' + a + ' (merged polities)')


def phase_named(pid, start, en, zh, why='phase renamed after a boundary change'):
    for p in d.phases(pid):
        if p['start'] == str(start):
            d.set_phase(p['phase_id'], name_en=en, name_zh=zh, source=W, reason=why)
            return p['phase_id']
    raise SystemExit(f'{pid}: no phase starting {start}')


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


def rating_copy(src):
    r = next(x for x in d.t['ratings'] if x['scope_id'] == src)
    return {k: r[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}


def nm(pid, t, en, zh, a='', b='', **kw):
    if pid in alive():
        d.add_name(pid, t, en, zh, start=a, end=b, source=W, **kw)


def rel(a, b, t, start='', end='', en='', zh='', **kw):
    if a in alive() and b in alive():
        d.add_relation(a, b, t, start=start, end=end, source=W, note_en=en, note_zh=zh, **kw)


# ---- D2 Kalmyk Khanate ------------------------------------------------------------------------------------------------
if KALMYK_START != 1633:
    span(KAL, start=KALMYK_START, start_precision='circa')
    d.set_ruler(rid(KAL, 'Kho Orluk', 1633), start=KALMYK_START, source=W,
                reason='led the Torghut to the lower Volga (c. 1630); counted from the start of the khanate (S55 D2)',
                note_en='Torghut taishi who led the migration to the Volga (c. 1630); listed as khan from 1633',
                note_zh='率土尔扈特部迁至伏尔加河下游（约1630年）之台吉；1633年起列为汗')
if KALMYK_END != 1771:
    span(KAL, end=KALMYK_END, drop_phases=True)
    trim_end(KAL, KALMYK_END, 'from 1724 the Russian government appointed viceroys and khans (S55 D2)')
    phase_named(KAL, 1721, 'Last Years of Ayuka', '阿玉奇晚年')

# ---- D3 Russian Empire's end and the Provisional Government ---------------------------------------------------------------
if RUSSIA_1917 == 'add':
    d.add_term('titles', id='title.minister_chairman', en='Minister-Chairman', zh='部长会议主席', gender='n', source=W)
    rr = d.add_polity(fields={'name_en': 'Russian Republic', 'name_zh': '俄罗斯共和国', 'region_id': 'reg.east_europe',
                              'present_day_codes': 'RUS;UKR;BLR;POL;FIN;EST;LVA;LTU;MDA;GEO;ARM;AZE;KAZ;UZB;TKM;KGZ;TJK',
                              'evidence_tier': 'A', 'founder_en': 'Georgy Lvov', 'founder_zh': '格奥尔基·李沃夫'},
                      spans=[{'start': 1917, 'end': 1917, 'source': W,
                              'note_en': 'The Provisional Government formed on 15 March 1917 (N.S.) after Nicholas II abdicated; republic proclaimed on 14 September 1917. Ends with the October Revolution (7 November 1917). Kept although it lasted about 8 months (I3 borderline; S55 D3 add).',
                              'note_zh': '尼古拉二世退位后于1917年3月15日（新历）组成临时政府；1917年9月14日宣布共和。十月革命（1917年11月7日）终。存续约8个月，仍予收录（I3边缘；S55 D3 add）。'}],
                      phases=[{'name_en': 'Provisional Government', 'name_zh': '临时政府', 'start': 1917, 'end': 1917}],
                      ratings={**rating_copy(RSF), 'method': 'manual', 'note_en': 'Copied from P01068; re-rate in Stage 3',
                               'note_zh': '暂录自P01068；第三阶段重评'},
                      source=W, reason_en='Provisional Government / Russian Republic, March–November 1917 (S55 D3 add)')
    NEW['rr'] = rr
    ruler(rr, 'Georgy Lvov', '格奥尔基·李沃夫', 1917, 1917, 'title.minister_chairman', 'head_of_government',
          'Minister-Chairman of the Provisional Government, March–July 1917')
    ruler(rr, 'Alexander Kerensky', '亚历山大·克伦斯基', 1917, 1917, 'title.minister_chairman', 'head_of_government',
          'Minister-Chairman of the Provisional Government, July–November 1917')

# ---- D4 Soviet Russia and the USSR --------------------------------------------------------------------------------------------
SOV = SU
if SOVIET_RUSSIA == 'merge':
    d.merge(SU, RSF, source=W, reason_en='one Soviet state from the October Revolution: the Union Treaty (1922) enlarged and '
            'renamed the Soviet state under the same party, government and leaders (as NGC → German Empire, S52)',
            reason_zh='自十月革命起为同一苏维埃国家：1922年联盟条约在同一党、政府与领导人之下扩大并更名（如北德意志邦联→德意志帝国，S52）')
    d.join_spans(SU, source=W, reason='one polity 1917–1991')
    join_rows(SU, 'Vladimir Lenin', 1917, 1922, 'Chairman of the Council of People\'s Commissars of the RSFSR and then the USSR (S55 D4)')
    join_rows(SU, 'Mikhail Kalinin', 1919, 1922, 'Chairman of the Central Executive Committee of the RSFSR and then the USSR (S55 D4)')
    d.set_polity(SU, founder_en='Vladimir Lenin', founder_zh='弗拉基米尔·列宁', source=W)

# ---- D5 the USSR after the end of the leading role (1990) ------------------------------------------------------------------
SU2 = None
if USSR_1990 == 'split':
    gs = rid(SU, 'Mikhail Gorbachev', 1985)
    d.set_ruler(gs, end=1990, source=W, reason='after 14 March 1990 the General Secretary is no longer a state role (A.3; S55 D5)')
    SU2 = d.split(SU, 1990, new={'name_en': 'Union of Soviet Socialist Republics', 'name_zh': '苏维埃社会主义共和国联盟',
                                 'qualifier_en': '1990–1991', 'qualifier_zh': '1990—1991年', 'founder_en': 'Mikhail Gorbachev',
                                 'founder_zh': '米哈伊尔·戈尔巴乔夫'},
                  reason_en='v1.14 (1): Article 6 rewritten on 14 March 1990 (end of the CPSU\'s leading role); the Union of 1990–1991 '
                            'lasted about 21 months, more than the year below which a remainder is a phase (S53, GDR)',
                  reason_zh='v1.14 (1)：1990年3月14日修改第6条（废除苏共领导地位）；1990—1991年之联盟存续约21个月，超过“剩余期不足约一年者作阶段”之限（S53，民主德国）',
                  source=W)
    NEW['su2'] = SU2
    phase_named(SU, 1985, 'Perestroika', '改革时期')
    phase_named(SU2, 1990, 'Presidency and Dissolution', '总统制与解体')
else:
    add_phase_at(SU, 1990, 'Presidency and Dissolution', '总统制与解体',
                 'final phase after the end of the leading role (14 March 1990; v1.20)')
    phase_named(SU, 1985, 'Perestroika', '改革时期')

# ---- D6 Russian Federation from 1991 -----------------------------------------------------------------------------------------
if RF_START != 1992:
    span(RF, start=RF_START)
    d.set_ruler(rid(RF, 'Boris Yeltsin', 1992), start=RF_START, source=W,
                reason='President of the RSFSR from 10 July 1991, of the independent Russian Federation from December 1991 (S55 D6)')

# ---- D7 Lithuania's second republic ------------------------------------------------------------------------------------------
if LT_START != 1990:
    span(LT2, start=LT_START)
    for nme in ('Kazimiera Prunskienė', 'Vytautas Landsbergis'):
        d.set_ruler(rid(LT2, nme, 1990), start=LT_START, source=W, reason='clipped to the span (A.7; S55 D7)')

# ---- D11 incumbents (checked November 2026) ------------------------------------------------------------------------------------
if INCUMBENTS:
    d.set_ruler(rid(EE2, 'Alar Karis', 2021), end=2026, source=W, reason='term ended 11 October 2026 (did not stand again)')
    ruler(EE2, 'Ülle Madise', '于勒·马迪塞', 2026, '', 'title.president', 'head_of_state',
          'elected by the Riigikogu on 2 September 2026, sworn in on 12 October 2026',
          note_en='Chancellor of Justice 2008–2026; first woman president of Estonia', note_zh='2008—2026年任司法总监；爱沙尼亚首位女总统')
    d.set_ruler(rid(LV2, 'Evika Siliņa', 2023), end=2026, source=W, reason='resigned 14 May 2026 after the coalition collapsed')
    ruler(LV2, 'Andris Kulbergs', '安德里斯·库尔贝格斯', 2026, '', 'title.prime_minister', 'head_of_government',
          'confirmed by the Saeima on 28 May 2026; his United List won the election of 3 October 2026',
          note_en='United List; confirmed 28 May 2026', note_zh='联合名单；2026年5月28日获议会批准')
    d.set_ruler(rid(LT2, 'Inga Ruginienė', 2025), end=2026, source=W, reason='cabinet resigned 23 June 2026; left office 14 July 2026')
    ruler(LT2, 'Mindaugas Sinkevičius', '明道加斯·辛克维丘斯', 2026, '', 'title.prime_minister', 'head_of_government',
          'approved by the Seimas on 30 June 2026, in office from 14 July 2026', note_en='Social Democratic Party leader',
          note_zh='社会民主党领袖')
    d.set_ruler(rid(MD, 'Alexandru Munteanu', 2025), end=2026, source=W, reason='resigned 3 July 2026; acting until 8 July 2026')
    ruler(MD, 'Vasile Tofan', '瓦西列·托凡', 2026, '', 'title.prime_minister', 'head_of_government',
          'Prime Minister from 22 July 2026 (Eugen Osmochescu acting 8–22 July, under a month: A.3)')

# ---- D8 Baltic republics (no structural change; relations below) ----------------------------------------------------------------

# ---- D1 present-day codes of the Soviet Union (all fifteen successor states) ----------------------------------------------------
if NOTES:
    for pid in [p for p in (SU, SU2) if p]:
        d.set_polity(pid, present_day_codes='RUS;UKR;BLR;UZB;KAZ;GEO;AZE;LTU;MDA;LVA;KGZ;TJK;ARM;TKM;EST', source=W)

# ---- D1 notes and names ----------------------------------------------------------------------------------------------------------
if NOTES:
    live = alive()
    if KALMYK_END != 1771:
        kal_en = ('Oirat (Torghut) khanate on the lower Volga from c. 1630, when Kho Orluk led his people there; nominal allegiance to the '
                  'tsar by sworn treaties (shert\') from 1655, with self-government under its own law code (1640). Peak under Ayuka '
                  '(1669–1724). Ends 1724: after Ayuka\'s death the Russian government made the succession an appointment — the governor '
                  'of Astrakhan installed Tseren Donduk as viceroy, and his oath restricted Kalmyk external relations (I5 V1, V3). '
                  'Nominally continued until 1771: Russian-appointed viceroys and khans (Donduk Dashi 1741, Ubashi 1761) and a council '
                  'imposed by Russia (1762); after Ubashi led most Kalmyks east towards Dzungaria (1771), Catherine II abolished the khanate.')
        kal_zh = ('伏尔加河下游之卫拉特（土尔扈特）汗国，约1630年和鄂尔勒克率部迁此；1655年起以誓约（舍尔特）名义效忠沙皇，依本族法典（1640年）'
                  '自治。阿玉奇时期（1669—1724年）为鼎盛。1724年终：阿玉奇死后俄国政府改继承为任命——阿斯特拉罕总督立策凌敦多布为代理汗，'
                  '其誓词限制卡尔梅克对外交往（I5 V1、V3）。名义上延续至1771年：俄国任命代理汗与汗（敦多克达什1741年、渥巴锡1761年），'
                  '并强设议事会（1762年）；渥巴锡率多数部众东返准噶尔（1771年）后，叶卡捷琳娜二世废除该汗国。')
    else:
        kal_en = ('Oirat (Torghut) khanate on the lower Volga from c. 1630; nominal allegiance to the tsar from 1655. From 1724 the Russian '
                  'government appointed viceroys and khans from Ayuka\'s family, counted here as investiture (S55 D2 alternative). Ends 1771: '
                  'Ubashi led most Kalmyks east towards Dzungaria and Catherine II abolished the khanate.')
        kal_zh = ('约1630年起伏尔加河下游之卫拉特（土尔扈特）汗国；1655年起名义效忠沙皇。1724年起俄国政府自阿玉奇家族中任命代理汗与汗，'
                  '此处视为册封（S55 D2备选）。1771年终：渥巴锡率多数部众东返准噶尔，叶卡捷琳娜二世废除该汗国。')
    span(KAL, note_en=kal_en, note_zh=kal_zh)

    # P00600: append the end of the Russian Empire to the S54 note
    s0 = d.spans(RUS)[-1]
    tail_en = (' Ends 1917: Nicholas II abdicated on 15 March 1917 (N.S.) and Grand Duke Michael declined the throne the next day; the '
               'monarchy ended (R1). ')
    tail_zh = '1917年终：尼古拉二世于1917年3月15日（新历）退位，米哈伊尔大公次日拒绝继位，君主制终结（R1）。'
    if RUSSIA_1917 == 'add':
        tail_en += 'The Russian Republic (Provisional Government, 1917) follows.'
        tail_zh += '其后为俄罗斯共和国（临时政府，1917年）。'
    else:
        tail_en += ('The Provisional Government (which proclaimed the Russian Republic on 14 September) governed until the October '
                    'Revolution (7 November 1917); at about eight months it is not counted as a polity (I3; Stage 7 list).')
        tail_zh += '临时政府（9月14日宣布俄罗斯共和国）执政至十月革命（1917年11月7日）；仅约八个月，不计为政权（I3；列入第七阶段清单）。'
    if 'Ends 1917' not in s0['note_en']:
        span(RUS, len(d.spans(RUS)), note_en=s0['note_en'] + tail_en, note_zh=s0['note_zh'] + tail_zh)

    if SOVIET_RUSSIA == 'separate':
        span(RSF, note_en='Soviet Russia from the October Revolution (7 November 1917), when the Second Congress of Soviets set up the Council of People\'s Commissars under Lenin; Russian Soviet Republic from January 1918, Russian Socialist Federative Soviet Republic under the constitution of July 1918. The Bolshevik regime that founded the state built the party-state (v1.14 (3)). Civil War 1918–1921. Ends 1922: with the Ukrainian and Byelorussian SSRs and the Transcaucasian SFSR it founded the Union of Soviet Socialist Republics (Treaty of 30 December 1922) and continued as a member republic (S52: a member ends when it joins a federal state).',
                  note_zh='自十月革命（1917年11月7日）起之苏维埃俄国，第二次全俄苏维埃代表大会成立以列宁为首之人民委员会；1918年1月称俄罗斯苏维埃共和国，1918年7月宪法定名俄罗斯社会主义联邦苏维埃共和国。建国之布尔什维克政权建立党国体制（v1.14 (3)）。1918—1921年内战。1922年终：与乌克兰、白俄罗斯两苏维埃社会主义共和国及外高加索苏维埃联邦社会主义共和国组成苏维埃社会主义共和国联盟（1922年12月30日条约），自身作为加盟共和国存续（S52：成员加入联邦国家即终）。')
        nm(RSF, 'official', 'Russian Soviet Republic', '俄罗斯苏维埃共和国', 1918, 1918)
        nm(RSF, 'official', 'Russian Socialist Federative Soviet Republic', '俄罗斯社会主义联邦苏维埃共和国', 1918, 1922)
        nm(RSF, 'historiographic', 'Soviet Russia', '苏维埃俄国')
    su_en = ('Founded by the Treaty on the Creation of the USSR (30 December 1922) and the constitution of 1924: a new federal state of '
             'the Russian, Ukrainian, Byelorussian and Transcaucasian Soviet republics (R1). Communist party-state: the party\'s leading role '
             'was written into Article 126 of the 1936 constitution and Article 6 of the 1977 constitution. Annexed the Baltic states (1940).')
    su_zh = ('依《苏联成立条约》（1922年12月30日）与1924年宪法建立：俄罗斯、乌克兰、白俄罗斯与外高加索诸苏维埃共和国之新联邦国家（R1）。'
             '共产党党国：党的领导地位载于1936年宪法第126条与1977年宪法第6条。1940年吞并波罗的海三国。')
    if SOVIET_RUSSIA == 'merge':
        su_en = ('Soviet Russia from the October Revolution (7 November 1917); the Bolshevik regime built the party-state (v1.14 (3)). Enlarged '
                 'and renamed by the Union Treaty (30 December 1922) under the same party and government (S55 D4 merge). Communist '
                 'party-state: the party\'s leading role was written into Article 126 of the 1936 constitution and Article 6 of the 1977 '
                 'constitution. Annexed the Baltic states (1940).')
        su_zh = ('自十月革命（1917年11月7日）起之苏维埃俄国，布尔什维克政权建立党国体制（v1.14 (3)）。1922年12月30日联盟条约在同一党与政府下'
                 '扩大并更名（S55 D4 merge）。共产党党国：党的领导地位载于1936年宪法第126条与1977年宪法第6条。1940年吞并波罗的海三国。')
    if USSR_1990 == 'split':
        su_en += (' Ends 1990: on 14 March 1990 the Congress of People\'s Deputies rewrote Article 6, ending the CPSU\'s leading role, and '
                  'created the office of President (v1.14 (1), as Czechoslovakia 1989, Poland 1989 and Bulgaria 1990).')
        su_zh += '1990年终：1990年3月14日人民代表大会修改第6条，废除苏共领导地位，并设总统职位（v1.14 (1)，同捷克斯洛伐克1989年、波兰1989年、保加利亚1990年）。'
        span(SU2, note_en='The Soviet Union after the end of the CPSU\'s constitutional leading role (14 March 1990): Gorbachev executive President (elected by the Congress of People\'s Deputies on 15 March 1990), other parties legalised; the union republics declared sovereignty (1990) and, after the August coup (1991), independence. Ends 1991: the Belovezha Accords (8 December) and the Alma-Ata Protocol (21 December) dissolved the Union; Gorbachev resigned on 25 December and the Soviet of the Republics dissolved the USSR on 26 December 1991. The Russian Federation is its continuator state.',
             note_zh='苏共宪法领导地位废除（1990年3月14日）后之苏联：戈尔巴乔夫任执行总统（1990年3月15日由人民代表大会选出），他党合法化；各加盟共和国宣布主权（1990年），八一九事件（1991年）后宣布独立。1991年终：《别洛韦日协定》（12月8日）与《阿拉木图议定书》（12月21日）解散联盟；戈尔巴乔夫于12月25日辞职，共和国院于1991年12月26日宣布苏联解体。俄罗斯联邦为其继续国。')
    else:
        su_en += (' On 14 March 1990 the Congress of People\'s Deputies rewrote Article 6, ending the CPSU\'s leading role, and created the '
                  'office of President (Gorbachev, 15 March 1990). The state carried on under its name and the amended 1977 constitution until it '
                  'dissolved, so 1990–1991 is its final phase, not a new polity (v1.20, as the GDR 1989–1990). Ends 1991: the Belovezha Accords '
                  '(8 December) and the Alma-Ata Protocol (21 December) dissolved the Union; Gorbachev resigned on 25 December and the Soviet of '
                  'the Republics dissolved the USSR on 26 December 1991. The Russian Federation is its continuator state.')
        su_zh += ('1990年3月14日人民代表大会修改第6条，废除苏共领导地位，并设总统职位（戈尔巴乔夫，1990年3月15日）。国家沿用原国名与经修改之1977年宪法直至解体，'
                  '故1990—1991年为其最后阶段，不另立政权（v1.20，同民主德国1989—1990年）。1991年终：《别洛韦日协定》（12月8日）与《阿拉木图议定书》（12月21日）'
                  '解散联盟；戈尔巴乔夫于12月25日辞职，共和国院于1991年12月26日宣布苏联解体。俄罗斯联邦为其继续国。')
    span(SU, note_en=su_en, note_zh=su_zh)

    span(RF, note_en='Independent from December 1991: the RSFSR (sovereignty declaration 12 June 1990; Yeltsin elected president 12 June 1991) ratified the Belovezha Accords and withdrew from the Union Treaty (12 December 1991) and was renamed Russian Federation (25 December 1991); continuator state of the USSR (UN seat). A member republic that becomes independent when a union dissolves is a new polity (S48: Serbia 2006). The constitution of 12 December 1993, after the constitutional crisis, is a phase (v1.9). The annexations of Crimea (2014) and of four Ukrainian regions (2022) are not internationally recognised; territorial change does not split (§3.2).',
         note_zh='1991年12月起独立：俄罗斯苏维埃联邦社会主义共和国（1990年6月12日主权宣言；1991年6月12日选出叶利钦为总统）批准《别洛韦日协定》并退出联盟条约（1991年12月12日），12月25日更名俄罗斯联邦；为苏联之继续国（承袭联合国席位）。联盟解体时独立之加盟共和国为新政权（S48：塞尔维亚2006年）。宪政危机后之1993年12月12日宪法作阶段（v1.9）。吞并克里米亚（2014年）及乌克兰四州（2022年）未获国际承认；领土变动不分立（§3.2）。')
    nm(RF, 'official', 'Russian Federation', '俄罗斯联邦', RF_START, '')

    span(UA, note_en='Independence declared by the Verkhovna Rada on 24 August 1991 and confirmed by referendum on 1 December 1991. One republic through the constitution of 1996, the Orange Revolution (2004), the reversals of 2010 and 2014 and the Revolution of Dignity (2014) (v1.9). Russia annexed Crimea (2014) and has occupied parts of the east and south since 2014 and 2022; territorial loss does not split (§3.2). Elections due in 2024 were postponed under martial law; Zelensky remains president.',
         note_zh='1991年8月24日最高拉达宣布独立，1991年12月1日公投确认。历经1996年宪法、橙色革命（2004年）、2010与2014年宪制反复及尊严革命（2014年），仍为同一共和国（v1.9）。俄国吞并克里米亚（2014年），并自2014、2022年起占领东部与南部部分地区；领土丧失不分立（§3.2）。原定2024年之选举因戒严推迟；泽连斯基继续任总统。')
    span(BY, note_en='Declared independence on 25 August 1991; renamed Republic of Belarus on 19 September 1991. Constitution of 1994; Lukashenko president since 1994, his powers extended by the referendums of 1996 and 2022. One republic (v1.9).',
         note_zh='1991年8月25日宣布独立；1991年9月19日更名白俄罗斯共和国。1994年宪法；卢卡申科自1994年任总统，1996与2022年公投扩大其权力。仍为同一共和国（v1.9）。')
    nm(BY, 'official', 'Republic of Belarus', '白俄罗斯共和国', 1991, '')
    span(MD, note_en='Declared independence on 27 August 1991. Transnistria has been outside its control since 1990–1992 (§3.2). Constitution of 1994; president elected by parliament 2000–2016, directly again from 2016 (v1.9).',
         note_zh='1991年8月27日宣布独立。德涅斯特河沿岸自1990—1992年起脱离其控制（§3.2）。1994年宪法；2000—2016年总统由议会选举，2016年起恢复直选（v1.9）。')
    span(PMR, note_en='Proclaimed on 2 September 1990 as the Pridnestrovian Moldavian SSR, a Soviet republic that sought to stay in the USSR; declared independence on 25 August 1991 and renamed Pridnestrovian Moldavian Republic (5 November 1991). Held the left bank of the Dniester after the war of 1992, with Russian troops present. De facto state, not recognised by any UN member and dependent on Russia; kept as a de facto independent state with its own government (as Abkhazia and South Ossetia). Presidential election due on 13 December 2026 (Krasnoselsky term-limited).',
         note_zh='1990年9月2日宣布成立德涅斯特河沿岸摩尔达维亚苏维埃社会主义共和国，谋求留在苏联；1991年8月25日宣布独立，11月5日更名德涅斯特河沿岸摩尔达维亚共和国。1992年战争后据有德涅斯特河左岸，有俄军驻扎。事实国家，未获任何联合国会员国承认且依赖俄国；因自有政府而作为事实独立国家收录（同阿布哈兹、南奥塞梯）。总统选举定于2026年12月13日（克拉斯诺谢利斯基任期届满不得连任）。')
    nm(PMR, 'historiographic', 'Transnistria', '德涅斯特河沿岸')

    span(EE1, note_en='Declared independent by the Salvation Committee on 24 February 1918, a day before German troops occupied the country; the Provisional Government took power on 11 November 1918 and won the War of Independence (Treaty of Tartu, 1920). Päts\'s self-coup (1934) and the constitution of 1938 are phases (v1.9). Ends 1940: Soviet occupation (June) and annexation (6 August 1940). The diplomatic service and government-in-exile of 1940–1991 held no territory (§3.3a).',
         note_zh='1918年2月24日救国委员会宣布独立，次日德军占领全境；1918年11月11日临时政府掌权，赢得独立战争（1920年《塔尔图和约》）。帕茨自我政变（1934年）与1938年宪法作阶段（v1.9）。1940年终：苏联占领（6月）并吞并（1940年8月6日）。1940—1991年之外交机构与流亡政府无领土（§3.3a）。')
    span(EE2, note_en='Independence restored on 20 August 1991, when the Supreme Council ended the transition begun on 30 March 1990 during the Moscow coup; constitution of 1992. Estonia holds itself legally continuous with the interwar republic, but the interruption of 51 years exceeds §3.3 criterion 5 (25 years), so it is a separate polity linked by restoration_of. Ülle Madise president from 12 October 2026.',
         note_zh='1991年8月20日恢复独立：莫斯科政变期间最高委员会结束1990年3月30日开始之过渡期；1992年宪法。爱沙尼亚在法律上自认与两次大战间共和国连续，但中断51年，超过§3.3第5条（25年）之限，故为另一政权，以restoration_of相连。2026年10月12日起于勒·马迪塞任总统。')
    span(LV1, note_en='Proclaimed on 18 November 1918 by the People\'s Council; War of Independence until 1920 (Treaty of Riga). Ulmanis\'s coup (1934) is a phase (v1.9). Ends 1940: Soviet occupation (17 June) and annexation (5 August 1940).',
         note_zh='1918年11月18日人民委员会宣布成立；独立战争至1920年（《里加和约》）。乌尔马尼斯政变（1934年）作阶段（v1.9）。1940年终：苏联占领（6月17日）并吞并（1940年8月5日）。')
    span(LV2, note_en='Independence restored on 21 August 1991 (declaration of 4 May 1990 with a transitional period); the constitution of 1922 (Satversme) was fully restored in 1993. Separate from the First Republic despite legal continuity: the interruption of 51 years exceeds §3.3 criterion 5. Andris Kulbergs prime minister from 28 May 2026; his United List won the Saeima election of 3 October 2026.',
         note_zh='1991年8月21日恢复独立（1990年5月4日宣言附过渡期）；1993年全面恢复1922年宪法（Satversme）。虽法律上连续，中断51年超过§3.3第5条，故与第一共和国分立。2026年5月28日起安德里斯·库尔贝格斯任总理；其联合名单赢得2026年10月3日议会选举。')
    span(LT1, note_en='Act of Independence of 16 February 1918 by the Council of Lithuania under German occupation (a monarchy under Mindaugas II was voted in July and revoked in November 1918); first government on 11 November 1918. Lost Vilnius to Poland (1920–1939). Smetona\'s coup (1926) is a phase (v1.9). Ends 1940: Soviet occupation (15 June) and annexation (3 August 1940).',
         note_zh='1918年2月16日立陶宛委员会在德国占领下通过独立法案（7月推选明道加斯二世为君，11月撤销）；1918年11月11日成立首届政府。维尔纽斯为波兰所据（1920—1939年）。斯梅托纳政变（1926年）作阶段（v1.9）。1940年终：苏联占领（6月15日）并吞并（1940年8月3日）。')
    if LT_START == 1990:
        lt_en = ('Act of the Re-Establishment of the State of Lithuania by the Supreme Council on 11 March 1990; the Council governed the republic '
                 'through the Soviet economic blockade (1990) and the January Events (1991). Counted from 1990: a declaration by a body that '
                 'already governs starts the polity (S51); recognised by the USSR on 6 September 1991. Constitution of 1992. Separate from the '
                 'First Republic: the interruption of 50 years exceeds §3.3 criterion 5.')
        lt_zh = ('1990年3月11日最高委员会通过《重建立陶宛国家法案》；该委员会历经苏联经济封锁（1990年）与一月事件（1991年）治理共和国。'
                 '自1990年起算：已执政之机构宣布独立即为政权之始（S51）；1991年9月6日获苏联承认。1992年宪法。中断50年超过§3.3第5条，'
                 '故与第一共和国分立。')
    else:
        lt_en = ('Act of the Re-Establishment of the State of Lithuania on 11 March 1990 (nominal start); counted from 1991, when the USSR '
                 'recognised its independence (6 September 1991) and it gained control of its borders and foreign relations (I1; S55 D7 '
                 'alternative). Constitution of 1992. Separate from the First Republic (§3.3 criterion 5).')
        lt_zh = ('1990年3月11日《重建立陶宛国家法案》（名义起始）；自1991年起算，是年苏联承认其独立（9月6日），始掌边境与外交（I1；S55 D7备选）。'
                 '1992年宪法。与第一共和国分立（§3.3第5条）。')
    span(LT2, note_en=lt_en, note_zh=lt_zh)
    for pid in (EE1, LV1, LT1):
        nm(pid, 'historiographic', 'interwar ' + {EE1: 'Estonia', LV1: 'Latvia', LT1: 'Lithuania'}[pid],
           '两次大战间' + {EE1: '爱沙尼亚', LV1: '拉脱维亚', LT1: '立陶宛'}[pid])

# ---- D10 relations ----------------------------------------------------------------------------------------------------------------
if RELATIONS:
    rel(KAL, RUS, 'vassal_of', 1655, KALMYK_END, 'nominal allegiance by sworn treaties (shert\')', '以誓约（舍尔特）名义效忠')
    rel(KAL, RUS, 'merged_into', KALMYK_END,
        en='Russian-appointed viceroys from 1724; khanate abolished 1771' if KALMYK_END == 1724 else 'khanate abolished by Catherine II',
        zh='1724年起由俄国任命代理汗；1771年废除' if KALMYK_END == 1724 else '叶卡捷琳娜二世废除汗国')
    first_soviet = SU if SOVIET_RUSSIA == 'merge' else RSF
    if RUSSIA_1917 == 'add':
        rel(RUS, NEW['rr'], 'succeeded_by', 1917, en='February Revolution', zh='二月革命')
        rel(NEW['rr'], first_soviet, 'succeeded_by', 1917, en='October Revolution', zh='十月革命')
    else:
        rel(RUS, first_soviet, 'succeeded_by', 1917, en='February and October Revolutions; Provisional Government in between (I3)',
            zh='二月革命与十月革命；其间为临时政府（I3）')
    rel(FIN, RUS, 'split_from', 1917, en='declaration of independence, 6 December 1917', zh='1917年12月6日宣布独立')
    for pid in (EE1, LV1, LT1):
        rel(pid, first_soviet, 'split_from', 1918, en='independence from Soviet Russia, recognised in the treaties of 1920',
            zh='脱离苏维埃俄国独立，1920年诸和约承认')
        rel(pid, SU, 'merged_into', 1940, en='annexed after the Soviet occupation of June 1940', zh='1940年6月苏联占领后被吞并')
    if SOVIET_RUSSIA == 'separate':
        rel(RSF, SU, 'merged_into', 1922, en='founding member of the USSR (Union Treaty, 30 December 1922)',
            zh='苏联创始加盟共和国（1922年12月30日联盟条约）')
    last_su = SU2 or SU
    for pid, other in ((EE2, EE1), (LV2, LV1), (LT2, LT1)):
        rel(pid, other, 'restoration_of', en='independence restored after Soviet rule (1940–1990/1991; §3.3 criterion 5)',
            zh='苏联统治（1940—1990/1991年）后恢复独立（§3.3第5条）')
    lt_from = SU if (LT_START == 1990 and SU2) else last_su
    rel(LT2, lt_from, 'split_from', LT_START, en='Act of Re-Establishment, 11 March 1990' if LT_START == 1990 else 'recognised 6 September 1991',
        zh='1990年3月11日重建国家法案' if LT_START == 1990 else '1991年9月6日获承认')
    for pid in (EE2, LV2, UA, BY, MD, GEO, ARM, AZE, KAZ, KGZ, TJK, UZB, TKM):
        rel(pid, last_su, 'split_from', 1991, en='dissolution of the Soviet Union (1991)', zh='苏联解体（1991年）')
    rel(PMR, last_su, 'split_from', 1991, en='declared independence 25 August 1991; claimed by Moldova',
        zh='1991年8月25日宣布独立；摩尔多瓦主张其主权')
    rel(last_su, RF, 'succeeded_by', RF_START, en='continuator state (UN seat)', zh='继续国（承袭联合国席位）')

# ---- D9 lineages ------------------------------------------------------------------------------------------------------------------
live = alive()
sov = [p for p in ([RSF] if SOVIET_RUSSIA == 'separate' else []) + [SU] + ([SU2] if SU2 else []) if p in live]
if RUSSIA_1917 == 'add':
    sov = [NEW['rr']] + sov
if LINEAGES == 'with_soviet':
    d.add_lineage('Russia', '俄罗斯', [RUS] + sov + [RF], source=W,
                  note_en='The Muscovite and Russian state from the Principality of Moscow (1263) to the Russian Empire (to 1917), Soviet '
                          'Russia (1917), the Soviet Union (1922) and the Russian Federation (1991), the USSR\'s continuator. Kievan Rus\' and '
                          'Vladimir-Suzdal are outside.',
                  note_zh='自莫斯科公国（1263年）至俄罗斯帝国（至1917年）、苏维埃俄国（1917年）、苏联（1922年）与其继续国俄罗斯联邦（1991年）'
                          '之莫斯科—俄罗斯国家。基辅罗斯与弗拉基米尔-苏兹达尔不在其内。')
elif LINEAGES == 'soviet_separate':
    d.add_lineage('Russia', '俄罗斯', [RUS, RF], source=W,
                  note_en='The Principality of Moscow and Russian Empire (1263–1917) and the Russian Federation (1991). The Soviet state is a '
                          'lineage of its own.', note_zh='莫斯科公国与俄罗斯帝国（1263—1917年）及俄罗斯联邦（1991年）。苏维埃国家另成统绪。')
    d.add_lineage('Soviet Union', '苏联', sov, source=W, note_en='Soviet Russia (1917) and the Soviet Union (1922–1991).',
                  note_zh='苏维埃俄国（1917年）与苏联（1922—1991年）。')
d.add_lineage('Lithuania', '立陶宛', [GDL, LT1, LT2], source=W,
              note_en='The Grand Duchy of Lithuania (c. 1236–1569), the interwar republic (1918–1940) and the restored republic (1990). '
                      'The Polish–Lithuanian Commonwealth (1569–1795) is in the Poland lineage.',
              note_zh='立陶宛大公国（约1236—1569年）、两次大战间共和国（1918—1940年）与恢复之共和国（1990年）。波兰立陶宛联邦（1569—1795年）列入波兰统绪。')
d.add_lineage('Estonia', '爱沙尼亚', [EE1, EE2], source=W, note_en='The interwar republic (1918–1940) and the restored republic (1991).',
              note_zh='两次大战间共和国（1918—1940年）与恢复之共和国（1991年）。')
d.add_lineage('Latvia', '拉脱维亚', [LV1, LV2], source=W, note_en='The interwar republic (1918–1940) and the restored republic (1991).',
              note_zh='两次大战间共和国（1918—1940年）与恢复之共和国（1991年）。')

d.save()
print('S55 done; polities:', len(d.t['polities']), 'unions:', len(d.t['unions']), 'lineages:', len(d.t['lineages']), 'new:', NEW)
