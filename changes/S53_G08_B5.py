"""S53 — Stage 2.11, regional pass G08 West, North and Central Europe, batch B5: polities starting 1914 or later (27 sheet rows).

Ireland (Irish Free State, Ireland), France (Fourth and Fifth Republics), Finland, Iceland (Kingdom and Republic), Germany
(Weimar Republic, Nazi Germany, the GDR and the Federal Republic), Austria (First Republic, Federal State, Second Republic),
Czechoslovakia (First and Third Republics, the Socialist Republic, the ČSFR) and its successors, Poland (Second Republic,
People's Republic, Third Republic), Hungary (the Horthy kingdom, Second Republic, People's Republic, Third Republic); plus the
Denmark–Iceland union and national lineages. Spans checked against English Wikipedia and news reports (incumbents, Nov 2026).
Rules: v1.9 (republics continue through regime changes), v1.14 (communist party-states), v1.15 (personal unions), v1.19,
§3.3/§3.3a (restorations, gaps; the S47 exile convention), I2, I3.
Decisions are switches below (see notes/sessions/2026-11-07-S53-G08-B5.md). Values are the approved choices (D10 = phase, Xuhui).

Run from the repo root:  python changes/S53_G08_B5.py   then  python scripts/validate.py
"""
import os, sys, json, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S53) -----------------------------------------------------------------------------------------
NOTES = True                  # D1: source and bilingual note on every B5 span; names; codes; incumbents (Hungary: Sulyok to 2026,
                              #     Forsthoffer acting, András Baka from 19 Aug 2026); ruler fixes at the edges touched
AUSTRIA_START = 1918          # D2: 1918 = Republic of German-Austria from 12 Nov 1918 (Renner's State Chancellery from 30 Oct);
                              #     1919 = keep
GERMANY = 'merge'             # D3: 'merge' = Weimar Republic and Nazi Germany one polity 1918–1945, the German Reich (v1.9: the
                              #     republic's state continued through one-party rule, the Weimar constitution was never repealed;
                              #     as Portugal 1910– with the Estado Novo); 'separate' = status quo
AUSTRIA_1934 = 'merge'        # D4: 'merge' = First Republic and Federal State of Austria one polity 1918–1938 (v1.9: the 1934
                              #     corporatist constitution under the same president); 'separate' = status quo
CZ_1939 = True                # D5: True = First Czechoslovak Republic to March 1939; the Second Republic (Czecho-Slovakia, Oct 1938 –
                              #     Mar 1939) is a phase (territorial loss + constitutional amendment, §3.2, v1.9); False = keep 1938
FRANCE_4 = 1944               # D6: 1944 = Fourth Republic from the Provisional Government (GPRF, 3 June 1944), the founding regime
                              #     of the 1946 constitution (v1.9; not a §3.3 restoration of the Third Republic: the 1875 laws were
                              #     not restored); 1946 = keep
VICHY = 'stage7'              # D7: 'stage7' = Vichy France (French State) to the Stage 7 list with the other WWII clients (I2);
                              #     'add' = add the French State 1940–1942 now (ends at the German occupation of the free zone)
POLAND_PRL = 1944             # D8: 1944 = Polish People's Republic from the PKWN (22 July 1944; v1.14 (3), as S48 D4); 1945 =
                              #     Provisional Government (1 Jan 1945); 1947 = keep
CSSR_END = 1989               # D9: 1989 = ČSSR ends with the repeal of Article 4 (29 Nov 1989; v1.14 (1)); ČSFR from 1989;
                              #     1990 = keep (renaming of April 1990)
GDR = 'phase'                 # D10 (Xuhui, S53): 'phase' approved. 'split' = GDR ends as a communist party-state on 1 Dec 1989 (leading role deleted, v1.14 (1));
                              #     the post-communist GDR (Dec 1989 – Oct 1990) a polity of its own; 'phase' = one polity to 1990,
                              #     the last ten months a phase (I3: under a year)
FINLAND = 'one'               # D11: 'one' = Finland one polity from 1917; the regency and the elected king of 1918 (never reigned)
                              #     are a phase before the 1919 republican constitution; 'separate' = Kingdom/Regency of Finland
                              #     1917–1919 split off
ICELAND = True                # D12: Denmark–Iceland personal union 1918–1944 (v1.15); regent Sveinn Björnsson 1941–1944
IRELAND_UNION = 'defer'       # D13: 'defer' = Commonwealth realms as personal unions decided at 2.14 with the dominion I2 item;
                              #     'record' = record the United Kingdom–Ireland union (1922–1949) now
LINEAGES = 'all'              # D16: 'all' = 12 national lineages; 'planned' = the 8 planned in S52 (England–Britain, France, Germany,
                              #     Austria, Hungary, Poland, Norway, Iceland); 'none'
RELATIONS = True              # D17

d = Data('.', session='S53')
W = 'enwiki'

IFS, IRL, FR3, FR4, FR5 = 'P01085', 'P01107', 'P01033', 'P01115', 'P01157'
FIN, ISK, ISR, DK = 'P01069', 'P01080', 'P01109', 'P00409'
WEI, NAZ, FRG, GDRp = 'P01073', 'P01103', 'P01137', 'P01136'
AT1, ATF, AT2, AH = 'P01082', 'P01104', 'P01113', 'P01028'
CS1, CS3, CSS, CSF, CZE, SVK = 'P01074', 'P01110', 'P01130', 'P01297', 'P01336', 'P01338'
PL2, PRL, PL3 = 'P01075', 'P01125', 'P01295'
HUK, HU2, HPR, HU3, HUN0 = 'P01083', 'P01114', 'P01135', 'P01294', 'P00367'
UK, GER, PL0, PLC, AUE = 'P00859', 'P01035', 'P00430', 'P00804', 'P00726'
B5 = [IFS, IRL, FR4, FR5, FIN, ISK, ISR, WEI, CS1, PL2, AT1, HUK, NAZ, ATF, CS3, AT2, HU2, PRL, CSS, HPR, GDRp, FRG, HU3, PL3,
      CSF, CZE, SVK]
NEW = {}
NAZp = WEI if GERMANY == 'merge' else NAZ        # polity that carries 1933–1945
ATFp = AT1 if AUSTRIA_1934 == 'merge' else ATF   # polity that carries 1934–1938

def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


def alive():
    return {p['polity_id'] for p in d.t['polities']}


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


def join_rows(pid, name, first_start, second_start, why, second_name=None):
    a, b = rid(pid, name, first_start), rid(pid, second_name or name, second_start)
    end = next(r['end'] for r in d.t['rulers'] if r['ruler_id'] == b)
    d.set_ruler(a, end=end, source=W, reason=why)
    d.delete_ruler(b, source=W, reason='same tenure as ' + a + ' (merged polities)')


def king(pid, en, zh, a, b, title='title.king', role='monarch', why='', note_en='', note_zh='', **kw):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=a, end=b, source=W,
                       reason=why or 'reign added (span extended or reign missing)', note_en=note_en, note_zh=note_zh, **kw)


def split_row(pid, name, start, last, resume, why):
    """A ruler whose tenure is cut by a gap: the row ends at `last`, a copy resumes at `resume`."""
    r0 = next(r for r in d.t['rulers'] if r['ruler_id'] == rid(pid, name, start))
    end = r0['end']
    d.set_ruler(r0['ruler_id'], end=last, source=W, reason=why)
    king(pid, r0['name_en'], r0['name_zh'], resume, end, title=r0['title_id'], role=r0['role'], why=why,
         note_en=r0['note_en'], note_zh=r0['note_zh'], alt_name_en=r0['alt_name_en'], alt_name_zh=r0['alt_name_zh'])


def gap_rulers(pid, last, resume, why):
    """Rulers around a new gap: rows across it are split, rows wholly inside are deleted, rows reaching into it are clipped."""
    for r in list(d.rulers(pid)):
        if not r['start']:
            continue
        a, b = int(r['start']), d._end(r['end'])
        if a <= last and b >= resume:
            split_row(pid, r['name_en'], r['start'], last, resume, why)
        elif a > last and b < resume:
            d.delete_ruler(r['ruler_id'], source=W, reason=why)
        elif a <= last < b < resume:
            d.set_ruler(r['ruler_id'], end=last, source=W, reason=why)
        elif last < a < resume <= b:
            d.set_ruler(r['ruler_id'], start=resume, source=W, reason=why)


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


def rating_copy(src):
    r = next(x for x in d.t['ratings'] if x['scope_id'] == src)
    return {k: r[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}


def merge_into(keep, absorb, en, zh, why):
    d.merge(keep, absorb, source=W, reason_en=en, reason_zh=zh)
    d.join_spans(keep, source=W, reason=why)


ENDRE = re.compile(r'\s*Ends \d{3,4}:.*$', re.S)
ENDRZ = re.compile(r'\d{3,4}年终：.*$', re.S)


def strip_end(en, zh):
    return ENDRE.sub('', en).strip(), ENDRZ.sub('', zh).strip()




def note_ruler(pid, name, start, en, zh):
    d.set_ruler(rid(pid, name, start), source=W, reason='note added (S53)', note_en=en, note_zh=zh)


if FRANCE_4 == 1944:
    d.add_term('titles', id='title.chairman_of_the_provisional_government', en='Chairman of the Provisional Government', zh='临时政府主席',
               gender='n', source=W)

# ---- D2 Austria from 1918 -----------------------------------------------------------------------------------------------------
if AUSTRIA_START == 1918:
    span(AT1, start=1918)
    d.set_ruler(rid(AT1, 'Karl Renner', 1919), start=1918, source=W, reason='State Chancellor of German-Austria from 30 October 1918',
                note_en='State Chancellor (Staatskanzler) of German-Austria from 30 October 1918; Federal Chancellor 1920',
                note_zh='1918年10月30日起任德意志奥地利国务总理；1920年为联邦总理')
    phase_named(AT1, 1918, 'German-Austria and Postwar Parliamentary Republic', '德意志奥地利与战后议会共和国')
king(AT1, 'Karl Seitz', '卡尔·赛茨', 1919, 1920, role='head_of_state', title='title.president_of_parliament',
     why='acting head of state as President of the Constituent National Assembly (5 March 1919 – 9 December 1920)',
     note_en='President of the Constituent National Assembly, acting as head of state until the first federal president (Hainisch) '
             'took office; before March 1919 the three presidents of the State Council acted jointly (no row, A.3)',
     note_zh='制宪国民议会议长，代行国家元首职务，至首任联邦总统海尼施就职；1919年3月前由国务委员会三名主席共同行使（不录，A.3）')

# ---- D4 Austria 1934 ----------------------------------------------------------------------------------------------------------
if AUSTRIA_1934 == 'merge':
    merge_into(AT1, ATF, 'The corporatist constitution of 1 May 1934 changed the regime of the same republic under the same president '
               '(v1.9, as Portugal 1933)', '1934年5月1日职团宪法改变了同一共和国之政体，总统未变（v1.9，同葡萄牙1933年）',
               'Federal State of Austria (1934–1938) as a phase of the First Republic (v1.9)')
    join_rows(AT1, 'Wilhelm Miklas', 1928, 1934, 'same tenure as federal president (1928–1938) across the 1934 constitution')
    join_rows(AT1, 'Engelbert Dollfuss', 1932, 1934, 'same tenure as chancellor (1932–1934) across the 1934 constitution')
    d.set_ruler(rid(AT1, 'Engelbert Dollfuss', 1932), source=W, reason='note',
                note_en='Governed without parliament from March 1933; murdered in the Nazi July Putsch (25 July 1934)',
                note_zh='1933年3月起不经议会执政；1934年7月25日纳粹政变中遇刺身亡')

# ---- D3 Germany 1918–1945 -----------------------------------------------------------------------------------------------------
if GERMANY == 'merge':
    merge_into(WEI, NAZ, 'The Nazi seizure of power changed the regime, not the state: the Weimar constitution was never repealed and '
               'the German Reich continued (v1.9, as Portugal 1926–1974)',
               '纳粹夺权改变的是政体而非国家：魏玛宪法从未废止，德意志国延续（v1.9，同葡萄牙1926—1974年）',
               'Weimar Republic and Nazi Germany one polity, the German Reich (v1.9)')
    join_rows(WEI, 'Paul von Hindenburg', 1925, 1933, 'same tenure as Reich President (1925–1934)')
    d.set_polity(WEI, name_en='German Reich', name_zh='德意志国', qualifier_en='', qualifier_zh='', source=W)
d.set_ruler(rid(NAZp, 'Adolf Hitler', 1933), end=1934, source=W, reason='Reich Chancellor 30 January 1933 – 2 August 1934',
            note_en='Reich Chancellor from 30 January 1933; on Hindenburg’s death (2 August 1934) the presidency was merged into his office '
                    'as Führer und Reichskanzler',
            note_zh='1933年1月30日任总理；1934年8月2日兴登堡去世后，总统职权并入其“元首兼总理”之职')
note_ruler(NAZp, 'Adolf Hitler', 1934, 'Führer und Reichskanzler from 2 August 1934 until his suicide (30 April 1945); his successors '
           'Dönitz (president) and Goebbels (chancellor) held office for under a month (A.3)',
           '1934年8月2日起任“元首兼总理”，至1945年4月30日自杀；继任之邓尼茨（总统）与戈培尔（总理）在任不足一月（A.3）')

# ---- D5 Czechoslovakia to 1939 ------------------------------------------------------------------------------------------------
if CZ_1939:
    span(CS1, end=1939)
    add_phase_at(CS1, 1939, 'Second Republic (Czecho-Slovakia)', '第二共和国（捷克—斯洛伐克）',
                 'after Munich: federalised Czecho-Slovak Republic (Oct 1938 – Mar 1939)')
    king(CS1, 'Jan Syrový', '扬·瑟洛维', 1938, 1938, role='head_of_government', title='title.prime_minister',
         why='Prime Minister 22 September – 1 December 1938', note_en='Also acting president after Beneš resigned (5 October – 30 November 1938)',
         note_zh='贝奈斯辞职后兼代总统（1938年10月5日—11月30日）')
    king(CS1, 'Emil Hácha', '埃米尔·哈查', 1938, 1939, role='head_of_state', title='title.president',
         why='President 30 November 1938 – 15 March 1939', note_en='Signed the protectorate agreement in Berlin (15 March 1939); afterwards '
         'State President of the Protectorate of Bohemia and Moravia (not a polity, I2)',
         note_zh='1939年3月15日于柏林签署保护国协定；其后任波希米亚和摩拉维亚保护国国家总统（非政体，I2）')
    king(CS1, 'Rudolf Beran', '鲁道夫·贝兰', 1938, 1939, role='head_of_government', title='title.prime_minister',
         why='Prime Minister 1 December 1938 – 15 March 1939')
    d.set_ruler(rid(CS1, 'Edvard Beneš', 1935), source=W, reason='note', note_en='Resigned on 5 October 1938, after Munich',
                note_zh='慕尼黑协定后于1938年10月5日辞职')

# ---- D6 France: Fourth Republic from the GPRF ---------------------------------------------------------------------------------
d.set_ruler(rid(FR4, 'René Coty', 1954), end=1958, source=W, reason='the Fourth Republic ends in 1958 (A.7); continued in the Fifth')
king(FR5, 'René Coty', '勒内·科蒂', 1958, 1959, role='head_of_state', title='title.president',
     why='President of the Republic until 8 January 1959 under the constitution of 4 October 1958',
     note_en='Elected under the Fourth Republic (1953); stayed in office under the new constitution until de Gaulle took over (8 January 1959)',
     note_zh='第四共和国时期当选（1953年）；新宪法施行后留任，至戴高乐就任（1959年1月8日）')
d.set_ruler(rid(FR4, 'Charles de Gaulle', 1958), end=1958, source=W, reason='last President of the Council (1 June 1958 – 8 January 1959); '
            'the Fifth Republic lists the president only (A.3)',
            note_en='Last President of the Council (from 1 June 1958); prime minister under the new constitution until he became president '
                    '(8 January 1959)', note_zh='第四共和国末任部长会议主席（1958年6月1日起）；新宪法下续任总理，至1959年1月8日就任总统')
if FRANCE_4 == 1944:
    span(FR4, start=1944)
    old, new = add_phase_at(FR4, 1947, 'Postwar Reconstruction and Parliamentary Republic', '战后重建与议会共和国',
                            'constitution of 27 October 1946')
    d.set_phase(old, name_en='Provisional Government', name_zh='临时政府时期', source=W, reason='GPRF 1944–1946')
    for en, zh, a, b, why in (('Charles de Gaulle', '夏尔·戴高乐', 1944, 1946, '3 June 1944 – 26 January 1946'),
                              ('Félix Gouin', '费利克斯·古安', 1946, 1946, '26 January – 24 June 1946'),
                              ('Georges Bidault', '乔治·比多', 1946, 1946, '24 June – 28 November 1946')):
        king(FR4, en, zh, a, b, role='head_of_state', title='title.chairman_of_the_provisional_government',
             why='Chairman of the Provisional Government, ' + why,
             note_en='Head of state and of government of the GPRF', note_zh='临时政府主席，兼为国家元首与政府首脑')
    note_ruler(FR4, 'Léon Blum', 1946, 'Last Chairman of the Provisional Government (16 December 1946 – 22 January 1947), until Auriol '
               'became President of the Republic', '末任临时政府主席（1946年12月16日—1947年1月22日），至奥里奥尔就任共和国总统')
    d.set_polity(FR4, founder_en='Charles de Gaulle', founder_zh='夏尔·戴高乐', source=W)

# ---- D7 Vichy -------------------------------------------------------------------------------------------------------------------
if VICHY == 'add':
    rc = rating_copy(FR3)
    vi = d.add_polity(fields={'name_en': 'French State', 'name_zh': '法兰西国', 'qualifier_en': 'Vichy', 'qualifier_zh': '维希',
                              'region_id': 'reg.west_europe', 'present_day_codes': 'FRA;DZA;MAR;TUN;SEN;MDG;VNM', 'evidence_tier': 'A',
                              'founder_en': 'Philippe Pétain', 'founder_zh': '菲利普·贝当'},
                      spans=[{'start': 1940, 'end': 1942, 'source': W}],
                      phases=[{'name_en': 'National Revolution and Collaboration', 'name_zh': '“国民革命”与通敌', 'start': 1940, 'end': 1942}],
                      ratings={**rc, 'method': 'manual', 'note_en': 'Copied from P01033; re-rate in Stage 3', 'note_zh': '暂录自P01033；第三阶段重评'},
                      source=W, reason_en='client state with its own army, fleet, empire and diplomacy until November 1942 (I1; I2 to be reviewed)')
    NEW['vichy'] = vi
    d.add_term('titles', id='title.chief_of_the_french_state', en='Chief of the French State', zh='法兰西国元首', gender='n', source=W)
    king(vi, 'Philippe Pétain', '菲利普·贝当', 1940, 1942, role='head_of_state', title='title.chief_of_the_french_state',
         why='Chief of the French State from 11 July 1940', note_en='Nominally until August 1944 (Sigmaringen)', note_zh='名义上至1944年8月（西格马林根）')
    for en, zh, a, b, why in (('Pierre Laval', '皮埃尔·赖伐尔', 1940, 1940, 'Vice-President of the Council, July – December 1940'),
                              ('Pierre-Étienne Flandin', '皮埃尔-艾蒂安·弗朗丹', 1940, 1941, 'Vice-President of the Council, Dec 1940 – Feb 1941'),
                              ('François Darlan', '弗朗索瓦·达尔朗', 1941, 1942, 'Vice-President of the Council, Feb 1941 – Apr 1942'),
                              ('Pierre Laval', '皮埃尔·赖伐尔', 1942, 1942, 'Head of Government from 18 April 1942')):
        king(vi, en, zh, a, b, role='head_of_government', title='title.prime_minister', why=why)

# ---- D8 Poland --------------------------------------------------------------------------------------------------------------------
if POLAND_PRL != 1947:
    span(PRL, start=POLAND_PRL)
    old, new = add_phase_at(PRL, 1948, 'Stalinist Consolidation', '斯大林主义巩固', 'unified party (PZPR, December 1948)')
    d.set_phase(old, name_en='Provisional Governments and Communist Takeover', name_zh='临时政府与共产党掌权', source=W,
                reason=f'{POLAND_PRL}–1947')
    d.set_ruler(rid(PRL, 'Bolesław Bierut', 1947), start=POLAND_PRL, source=W, reason='head of state as Chairman of the State National Council',
                note_en='Chairman of the State National Council (KRN) 1944–1947, then President 1947–1952',
                note_zh='1944—1947年任全国人民代表会议（KRN）主席，1947—1952年任总统')
    d.set_ruler(rid(PRL, 'Władysław Gomułka', 1947), start=POLAND_PRL, source=W, reason='party leader of the PPR from November 1943',
                note_en='General Secretary of the Polish Workers’ Party (PPR) 1943–1948; First Secretary of the PZPR 1956–1970 (later row)',
                note_zh='1943—1948年任波兰工人党（PPR）总书记；1956—1970年任波兰统一工人党第一书记（另行）')

# ---- D9 ČSSR end ---------------------------------------------------------------------------------------------------------------
if CSSR_END == 1989:
    span(CSS, end=1989)
    span(CSF, start=1989)
    d.delete_ruler(rid(CSS, 'Ladislav Adamec', 1989), source=W,
                   reason='chairman of the KSČ from 20 December 1989, after the party lost its leading role (29 November); not a ruler (A.3)')
    hv = rid(CSS, 'Václav Havel', 1989)
    d.move_rulers([hv], CSF, source=W, reason='elected president on 29 December 1989, after the ČSSR ended (v1.14)')
    join_rows(CSF, 'Václav Havel', 1989, 1990, 'one tenure as president of Czechoslovakia (29 Dec 1989 – 20 Jul 1992)')
    d.set_ruler(rid(CSF, 'Marián Čalfa', 1990), start=1989, source=W, reason='Prime Minister from 10 December 1989')
    phase_named(CSS, 1988, 'Late Normalisation and Velvet Revolution', '正常化晚期与天鹅绒革命')
    phase_named(CSF, 1989, 'Velvet Revolution and Post-communist Federation', '天鹅绒革命后与后共产主义联邦')

# ---- D10 GDR -------------------------------------------------------------------------------------------------------------------
if GDR == 'split':
    krenz = [r['ruler_id'] for r in d.rulers(GDRp) if r['name_en'] == 'Egon Krenz']
    gn = d.split(GDRp, 1989, new={'name_en': 'German Democratic Republic', 'name_zh': '德意志民主共和国', 'qualifier_en': '1989–1990',
                                  'qualifier_zh': '1989—1990年', 'founder_en': '', 'founder_zh': ''},
                 rulers_to_old=krenz, source=W, reason_en='leading role of the SED deleted from the constitution, 1 December 1989 (v1.14 (1))',
                 reason_zh='1989年12月1日宪法删除统一社会党领导地位（v1.14 (1)）')
    NEW['gdr'] = gn
    for r in d.t['relations']:
        if r['from_id'] == GDRp and r['to_id'] == gn and r['type'] == 'succeeded_by':
            r.update({'start': '1989', 'note_en': 'Leading role of the SED deleted (1 December 1989)', 'note_zh': '删除统一社会党领导地位（1989年12月1日）'})
            d._touch('relations')
    phase_named(gn, 1989, 'Peaceful Revolution and Unification', '和平革命与统一')
    phase_named(GDRp, 1980, 'Late Stagnation and Crisis', '晚期停滞与危机')
    GDRn = gn
else:
    add_phase_at(GDRp, 1989, 'Peaceful Revolution and Unification', '和平革命与统一', 'leading role deleted 1 December 1989')
    GDRn = GDRp
king(GDRn, 'Hans Modrow', '汉斯·莫德罗', 1989, 1990, role='head_of_government', title='title.chairman_of_the_council_of_ministers',
     why='Chairman of the Council of Ministers 13 November 1989 – 12 April 1990', note_en='De facto leader after the SED lost its leading role',
     note_zh='统一社会党失去领导地位后为实际领导人')
king(GDRn, 'Lothar de Maizière', '洛塔尔·德梅齐埃', 1990, 1990, role='head_of_government', title='title.prime_minister',
     why='Prime Minister 12 April – 2 October 1990 (after the free elections of 18 March 1990)')

# ---- D11 Finland -----------------------------------------------------------------------------------------------------------------
king(FIN, 'Pehr Evind Svinhufvud', '佩尔·埃文德·斯文胡武德', 1918, 1918, role='regent', title='title.regent_shezheng',
     why='Regent 18 May – 12 December 1918', note_en='Supreme power (regent) under the 1772 Instrument of Government, before and after the '
     'election of Frederick Charles of Hesse as king (9 October 1918; renounced 14 December 1918, never reigned)',
     note_zh='依1772年政府组织法行使最高权力（摄政）；其间黑森的弗里德里希·卡尔于1918年10月9日当选国王，12月14日放弃，未曾即位')
king(FIN, 'Carl Gustaf Mannerheim', '卡尔·古斯塔夫·曼纳海姆', 1918, 1919, role='regent', title='title.regent_shezheng',
     why='Regent 12 December 1918 – 26 July 1919', note_en='Confirmed the republican Constitution Act (17 July 1919)', note_zh='批准共和政体宪法（1919年7月17日）')
note_ruler(FIN, 'Pehr Evind Svinhufvud', 1917, 'Chairman of the Senate (27 November 1917 – 27 May 1918), which declared independence',
           '参议院主席（1917年11月27日—1918年5月27日），参议院宣布独立')
if FINLAND == 'one':
    old, new = add_phase_at(FIN, 1920, 'Interwar Republic and Wartime Survival', '两次大战间共和国与战时求存', 'republic from 1919')
    d.set_phase(old, name_en='Independence, Civil War and Regency', name_zh='独立、内战与摄政', source=W, reason='1917–1919')
else:
    fr = d.split(FIN, 1919, new={'name_en': 'Republic of Finland', 'name_zh': '芬兰共和国', 'founder_en': 'Kaarlo Juho Ståhlberg',
                                 'founder_zh': '卡尔洛·尤霍·斯托尔贝里'},
                 old={'name_en': 'Kingdom of Finland', 'name_zh': '芬兰王国', 'qualifier_en': 'Regency', 'qualifier_zh': '摄政时期'},
                 source=W, reason_en='republican Constitution Act of 17 July 1919 (R1)', reason_zh='1919年7月17日共和政体宪法（R1）')
    NEW['finrep'] = fr
    for r in d.t['relations']:
        if r['from_id'] == FIN and r['to_id'] == fr and r['type'] == 'succeeded_by':
            r.update({'start': '1919', 'note_en': 'Constitution Act of 17 July 1919', 'note_zh': '1919年7月17日宪法'})
            d._touch('relations')

# ---- D12 Iceland -------------------------------------------------------------------------------------------------------------------
king(ISK, 'Sveinn Björnsson', '斯韦因·比约恩松', 1941, 1944, role='regent', title='title.regent_shezheng',
     why='Regent (ríkisstjóri) elected by the Althing, 17 June 1941 – 17 June 1944',
     note_en='The Althing assumed the king’s powers after the German occupation of Denmark (10 April 1940) and elected him regent; first '
             'president of the republic (1944)', note_zh='德国占领丹麦（1940年4月10日）后，阿尔廷议会接掌国王职权并选其为摄政；共和国首任总统（1944年）')
note_ruler(ISK, 'Christian X', 1918, 'King of Iceland under the Act of Union; from April 1940 cut off by the occupation of Denmark',
           '依联合法为冰岛国王；1940年4月起因丹麦被占领而与冰岛隔绝')
if ICELAND:
    d.add_union('Denmark and Iceland', '丹麦—冰岛联合', [(DK, 1918, 1944), (ISK, 1918, 1944)], source=W,
                note_en='Danish–Icelandic Act of Union (1 December 1918): Iceland a sovereign kingdom sharing the Danish king; Denmark conducted '
                        'its foreign affairs on its behalf. Either side could end it after 1943; Iceland did so by referendum and proclaimed '
                        'the republic on 17 June 1944.',
                note_zh='1918年12月1日丹冰联合法：冰岛为主权王国，与丹麦共戴一君；丹麦代其处理外交。1943年后任一方可终止；冰岛经公投于1944年6月17日宣布成立共和国，联合遂告终。')

# ---- D13 Ireland ---------------------------------------------------------------------------------------------------------------------
king(IFS, 'George VI', '乔治六世', 1936, 1937, why='king from 12 December 1936 (Executive Authority (External Relations) Act 1936)',
     note_en='The Free State recognised the abdication by its own act (12 December 1936); under the 1937 constitution the king acted for '
             'Ireland only in external relations until 1949', note_zh='自由邦以本国法律承认爱德华八世退位（1936年12月12日）；1937年宪法下国王仅代表爱尔兰处理对外事务，至1949年')
if IRELAND_UNION == 'record':
    d.add_union('United Kingdom and Ireland', '英国—爱尔兰联合', [(UK, 1922, 1949), (IFS, 1922, 1937), (IRL, 1937, 1949)], source=W,
                note_en='The Irish Free State shared the British monarch as a dominion; under the External Relations Act (1936) the king acted for '
                        'Ireland in external relations until the Republic of Ireland Act took effect (18 April 1949).',
                note_zh='爱尔兰自由邦作为自治领与英国共戴一君；依《对外关系法》（1936年），国王代表爱尔兰处理对外事务，至《爱尔兰共和国法》生效（1949年4月18日）。')

# ---- D1 Hungary: incumbents and wartime notes -------------------------------------------------------------------------------------------
d.set_ruler(rid(HU3, 'Tamás Sulyok', 2024), end=2026, source=W, reason='term ended by the 17th amendment of the Fundamental Law (20 July 2026)')
king(HU3, 'Ágnes Forsthoffer', '阿格奈什·福斯特霍费尔', 2026, 2026, role='head_of_state', title='title.president', is_acting='true',
     why='acting head of state as Speaker of the National Assembly, 20 July – 19 August 2026')
king(HU3, 'András Baka', '安德拉什·鲍卡', 2026, '', role='head_of_state', title='title.president',
     why='elected by the National Assembly on 11 August 2026; took office 19 August 2026',
     note_en='Former president of the Supreme Court (2009–2011)', note_zh='前最高法院院长（2009—2011年）')
for r in [r for r in d.rulers(HUK) if r['name_en'] == 'Ferenc Szálasi']:
    d.set_ruler(r['ruler_id'], source=W, reason='note', note_en='Installed by Germany after Horthy was deposed (16 October 1944); his Arrow '
                'Cross government held a shrinking western part of the country until spring 1945', note_zh='霍尔蒂被废黜（1944年10月16日）后由德国扶植；'
                '其箭十字党政府控制日益缩小的西部，至1945年春')
note_ruler(HUK, 'Béla Miklós', 1944, 'Provisional National Government at Debrecen (22 December 1944), formed under Soviet occupation; it '
           'continued the kingdom’s institutions (the High National Council acted collectively as head of state, A.3)',
           '德布勒森临时国民政府（1944年12月22日），于苏联占领下组成，延续王国体制（最高国民委员会集体行使元首职权，A.3）')
note_ruler(HUK, 'Miklós Horthy', 1920, 'Regent of the kingless kingdom; deposed by the Germans (Operation Panzerfaust, 16 October 1944)',
           '无君王国之摄政；1944年10月16日为德军所废（铁拳行动）')

# ---- D17 relations ---------------------------------------------------------------------------------------------------------------
live = alive()
if RELATIONS:
    def rel(a, b, t, s='', en='', zh='', e=''):
        if a in live and b in live:
            d.add_relation(a, b, t, start=s, end=e, source=W, note_en=en, note_zh=zh)
    rel(IFS, IRL, 'succeeded_by', 1937, 'Constitution of Ireland (29 December 1937)', '爱尔兰宪法（1937年12月29日）')
    rel(FR3, FR4, 'succeeded_by', '', 'After Vichy (1940–1944): Provisional Government of the French Republic' if FRANCE_4 == 1944
        else 'After Vichy and the Provisional Government (1940–1946)', '维希政权（1940—1944年）之后：法兰西共和国临时政府' if FRANCE_4 == 1944
        else '维希政权与临时政府（1940—1946年）之后')
    rel(FR4, FR5, 'succeeded_by', 1958, 'Constitution of 4 October 1958', '1958年10月4日宪法')
    if 'vichy' in NEW:
        rel(FR3, NEW['vichy'], 'succeeded_by', 1940, 'Full powers voted to Pétain (10 July 1940)', '国民议会授予贝当全权（1940年7月10日）')
    if 'finrep' in NEW:
        pass   # split() links FIN -> new republic
    rel(ISK, DK, 'split_from', 1918, 'Danish–Icelandic Act of Union (1 December 1918)', '丹冰联合法（1918年12月1日）')
    rel(ISK, ISR, 'succeeded_by', 1944, 'Republic proclaimed at Þingvellir (17 June 1944)', '于议会平原宣布成立共和国（1944年6月17日）')
    if GERMANY == 'separate':
        rel(WEI, NAZ, 'succeeded_by', 1933, 'Nazi seizure of power', '纳粹夺权')
    rel(NAZp, FRG, 'succeeded_by', '', 'After the Allied occupation (1945–1949); the Federal Republic regarded itself as identical with the Reich',
        '盟军占领（1945—1949年）之后；联邦德国自视与德意志国同一')
    rel(NAZp, GDRp, 'succeeded_by', '', 'After the Allied occupation (1945–1949), in the Soviet zone', '盟军占领（1945—1949年）之后，于苏占区')
    rel(GDRn, FRG, 'merged_into', 1990, 'Accession under Article 23 of the Basic Law (3 October 1990)', '依基本法第23条加入（1990年10月3日）')
    rel(AT1, AH, 'split_from', 1918 if AUSTRIA_START == 1918 else '', 'Dissolution of Austria-Hungary; German-Austria proclaimed 12 November 1918',
        '奥匈帝国解体；1918年11月12日宣布德意志奥地利')
    if AUSTRIA_1934 == 'separate':
        rel(AT1, ATF, 'succeeded_by', 1934, 'Corporatist constitution of 1 May 1934', '1934年5月1日职团宪法')
    rel(ATFp, NAZp, 'merged_into', 1938, 'Anschluss (13 March 1938)', '德奥合并（1938年3月13日）')
    rel(AT2, AT1, 'restoration_of', '', 'Declaration of independence (27 April 1945); the 1920/1929 constitution restored (§3.3 criterion 4: a new republic)',
        '独立宣言（1945年4月27日）；恢复1920/1929年宪法（§3.3第4条：新共和国）')
    rel(CS1, AH, 'split_from', 1918, 'Independence proclaimed in Prague (28 October 1918)', '布拉格宣布独立（1918年10月28日）')
    rel(CS3, CS1, 'restoration_of', '', 'Restored after the German occupation (§3.3 criterion 4: Third Republic)', '德国占领后恢复（§3.3第4条：第三共和国）')
    rel(CS3, CSS, 'succeeded_by', 1948, 'Communist coup (25 February 1948)', '共产党政变（1948年2月25日）')
    rel(CSS, CSF, 'succeeded_by', CSSR_END, 'Article 4 repealed (29 November 1989)' if CSSR_END == 1989 else 'Renamed (April 1990)',
        '废除宪法第4条（1989年11月29日）' if CSSR_END == 1989 else '更名（1990年4月）')
    rel(CZE, CSF, 'split_from', '', 'Dissolution of Czechoslovakia (1 January 1993)', '捷克斯洛伐克解体（1993年1月1日）')
    rel(SVK, CSF, 'split_from', '', 'Dissolution of Czechoslovakia (1 January 1993)', '捷克斯洛伐克解体（1993年1月1日）')
    rel(PL2, PLC, 'restoration_of', '', 'Independence restored (11 November 1918), after the partitions (1795)', '瓜分（1795年）后恢复独立（1918年11月11日）')
    rel(PL2, PRL, 'succeeded_by', '', 'After the German and Soviet occupation (1939–1944)', '德苏占领（1939—1944年）之后')
    rel(PRL, PL3, 'succeeded_by', 1989, 'Amendment of 29 December 1989', '1989年12月29日修宪')
    rel(HUK, HUN0, 'restoration_of', '', 'Kingdom restored by Act I of 1920 (§3.3 fails: no returning house, 71 years)',
        '1920年第一号法律恢复王国（不符§3.3：无王室复位，相隔71年）')
    rel(HUK, AH, 'split_from', '', 'Hungary left the union in 1918; the kingdom was restored in 1920 after the republics of 1918–1919',
        '匈牙利于1918年脱离联合；经1918—1919年诸共和国后于1920年恢复王国')
    rel(HUK, HU2, 'succeeded_by', 1946, 'Act I of 1946 (1 February 1946)', '1946年第一号法律（1946年2月1日）')
    rel(HU2, HPR, 'succeeded_by', 1949, 'Constitution of 20 August 1949', '1949年8月20日宪法')
    rel(HPR, HU3, 'succeeded_by', 1989, 'Amended constitution, Republic proclaimed (23 October 1989)', '修订宪法，宣布共和国（1989年10月23日）')
    rel('P00947', 'P00356', 'restoration_of', '', 'Norwegian Constitution of 17 May 1814; independent kingdom again after 277 years as a Danish province',
        '1814年5月17日挪威宪法；作为丹麦行省277年后重为独立王国')

# ---- D16 lineages ----------------------------------------------------------------------------------------------------------------------
live = alive()
LIN = [
    ('England and Britain', '英格兰与英国', ['P00235', 'P01428', 'P00487', 'P01429', UK],
     'The Kingdom of England (Wessex; Anglo-Danish 1016–1042; from 1066), the Commonwealth (1649–1660), and Great Britain / the United Kingdom '
     '(1707, R1: union with Scotland). Scotland is outside the lineage.',
     '英格兰王国（威塞克斯；1016—1042年丹麦王朝；1066年起）、英格兰共和国（1649—1660年）及大不列颠/联合王国（1707年，R1：与苏格兰合并）。苏格兰不在此统绪内。'),
    ('France', '法国', ['P00339', 'P00904', 'P00920', 'P00949', 'P00972', 'P01001', 'P01008', FR3, FR4, FR5],
     'The French state from West Francia (843): the Kingdom, the First Republic (1792), First Empire (1804), Bourbon Restoration (1814), July '
     'Monarchy (1830), Second Republic (1848), Second Empire (1852), Third Republic (1870), Fourth Republic (1944/1946) and Fifth Republic (1958). '
     'Vichy France (1940–1944) is not in the data.',
     '自西法兰克（843年）以来之法国：王国、第一共和国（1792年）、第一帝国（1804年）、波旁复辟（1814年）、七月王朝（1830年）、第二共和国（1848年）、'
     '第二帝国（1852年）、第三共和国（1870年）、第四共和国（1944/1946年）与第五共和国（1958年）。维希法国（1940—1944年）未收录。'),
    ('Germany', '德国', [GER, WEI, NAZ, FRG],
     'The German Empire (from the North German Confederation, 1867), the German Reich of the Weimar Republic and Nazi Germany (1918), and the '
     'Federal Republic (1949). The Holy Roman Empire, Prussia and the GDR (a parallel state, 1949–1990) are outside.',
     '德意志帝国（源自1867年北德意志邦联）、魏玛共和国与纳粹德国时期之德意志国（1918年）及联邦德国（1949年）。神圣罗马帝国、普鲁士及民主德国（1949—1990年并立之国）不在此统绪内。'),
    ('Austria', '奥地利', [AUE, AH, AT1, ATF, AT2],
     'The Archduchy of Austria and Austrian Empire (1453), Austria-Hungary (1867), the First Republic (1918) and the Second Republic (1945).',
     '奥地利大公国与奥地利帝国（1453年）、奥匈帝国（1867年）、第一共和国（1918年）与第二共和国（1945年）。'),
    ('Hungary', '匈牙利', [HUN0, HUK, HU2, HPR, HU3],
     'The Kingdom of Hungary (895–1849), the restored kingdom (1920), the Second Republic (1946), the People’s Republic (1949) and the Third '
     'Republic (1989). Austria-Hungary (1867–1918) is in the Austria lineage.',
     '匈牙利王国（895—1849年）、复辟王国（1920年）、第二共和国（1946年）、人民共和国（1949年）与第三共和国（1989年）。奥匈帝国（1867—1918年）列入奥地利统绪。'),
    ('Poland', '波兰', [PL0, PLC, PL2, PRL, PL3],
     'The Kingdom of Poland (960), the Polish–Lithuanian Commonwealth (1569–1795), the Second Republic (1918), the People’s Republic (1944) and '
     'the Third Republic (1989). The Duchy of Warsaw (1807–1813) is outside.',
     '波兰王国（960年）、波兰立陶宛联邦（1569—1795年）、第二共和国（1918年）、人民共和国（1944年）与第三共和国（1989年）。华沙公国（1807—1813年）不在此统绪内。'),
    ('Norway', '挪威', ['P00356', 'P00947'],
     'The medieval Kingdom of Norway (872–1537) and the Kingdom of Norway since 1814; between them a Danish province (gap > 25 years, §3.3).',
     '中世纪挪威王国（872—1537年）与1814年以来之挪威王国；其间为丹麦行省（中断逾25年，§3.3）。'),
    ('Iceland', '冰岛', ['P00401', ISK, ISR],
     'The Icelandic Commonwealth (930–1262), the Kingdom of Iceland (1918) and the Republic (1944); between 1262 and 1918 under Norway and Denmark.',
     '冰岛联邦（930—1262年）、冰岛王国（1918年）与共和国（1944年）；1262—1918年间属挪威与丹麦。'),
    ('Czechoslovakia', '捷克斯洛伐克', [CS1, CS3, CSS, CSF],
     'The First Republic (1918), the Third Republic (1945), the Czechoslovak Socialist Republic (1948) and the Czech and Slovak Federative Republic '
     '(to 1992). Bohemia and the two successor republics are outside.',
     '第一共和国（1918年）、第三共和国（1945年）、捷克斯洛伐克社会主义共和国（1948年）与捷克和斯洛伐克联邦共和国（至1992年）。波希米亚及两个继承共和国不在此统绪内。'),
    ('Ireland', '爱尔兰', [IFS, IRL], 'The Irish Free State (1922) and Ireland (1937).', '爱尔兰自由邦（1922年）与爱尔兰（1937年）。'),
    ('Switzerland', '瑞士', ['P01430', 'P00910', 'P01431', 'P01003'],
     'The Old Swiss Confederacy (1291–1798), the Helvetic Republic (1798–1803), the Swiss Confederation of the Mediation and Restoration '
     '(1803–1848) and the federal state (1848).',
     '旧瑞士邦联（1291—1798年）、海尔维第共和国（1798—1803年）、调停与复辟时期之瑞士邦联（1803—1848年）及联邦国家（1848年）。'),
    ('Netherlands', '荷兰', ['P00812', 'P00905', 'P00925', 'P00950'],
     'The Dutch Republic (1581–1795), the Batavian Republic (1795–1806), the Kingdom of Holland (1806–1810) and the Kingdom of the Netherlands (1813).',
     '荷兰共和国（1581—1795年）、巴达维亚共和国（1795—1806年）、荷兰王国（拿破仑时期，1806—1810年）与荷兰王国（1813年）。'),
]
PLANNED = {'England and Britain', 'France', 'Germany', 'Austria', 'Hungary', 'Poland', 'Norway', 'Iceland'}
if LINEAGES != 'none':
    for en, zh, mem, nen, nzh in LIN:
        if LINEAGES == 'planned' and en not in PLANNED:
            continue
        mem = [m for m in dict.fromkeys(mem) if m in live]
        if 'finrep' in NEW and FIN in mem:
            mem.append(NEW['finrep'])
        d.add_lineage(en, zh, mem, source=W, note_en=nen, note_zh=nzh)

# ---- D1 notes, names, codes --------------------------------------------------------------------------------------------------------
live = alive()
NOTE = {
    IFS: ('Irish Free State, a dominion under the Anglo-Irish Treaty (1921), from its constitution of 6 December 1922 (the Provisional Government '
          'of January–December 1922 prepared it). It had its own army, revenue and diplomatic service (League of Nations 1923, legation in Washington '
          '1924); dominion status against I2 is on the 2.14 list. Ends 1937: replaced by the Constitution of Ireland (29 December 1937), which renamed '
          'the state and created an elected presidency (v1.19 (c): a new name with a new constitution).',
          '爱尔兰自由邦，依英爱条约（1921年）为自治领，始于1922年12月6日宪法（1922年1—12月临时政府为其筹备）。拥有本国军队、财政与外交机构（1923年加入国际联盟，'
          '1924年驻华盛顿使馆）；自治领地位与I2之关系列入2.14复核。1937年终：爱尔兰宪法（1937年12月29日）取而代之，更改国名并设民选总统（v1.19 (c)：新国名伴随新宪法）。'),
    IRL: ('Ireland (Éire), from the Constitution of 29 December 1937, with an elected president as head of state (Douglas Hyde from June 1938). Until '
          '1949 the king still acted for the state in external relations (External Relations Act 1936); the Republic of Ireland Act (in force 18 April '
          '1949) ended this and the state left the Commonwealth. Since 1949 “Republic of Ireland” is the description of the state; its constitutional '
          'name is Ireland.',
          '爱尔兰（Éire），始于1937年12月29日宪法，以民选总统为国家元首（1938年6月起为道格拉斯·海德）。至1949年英王仍代表该国处理对外事务（1936年《对外关系法》）；'
          '《爱尔兰共和国法》（1949年4月18日生效）终止此安排，该国退出英联邦。1949年起“爱尔兰共和国”为国家之法定描述，宪法国名为爱尔兰。'),
    FR4: (('French Republic from the Provisional Government (GPRF), formed by the French Committee of National Liberation at Algiers on 3 June 1944 '
           'and in Paris from late August 1944. It declared that the Republic had never ceased and annulled the acts of Vichy, but it did not restore '
           'the constitutional laws of 1875 (rejected by referendum, October 1945), so it does not continue the Third Republic (§3.3 criterion 3). '
           'The constitution of 27 October 1946 created the Fourth Republic, a phase of the republic the GPRF founded (v1.9). Before 1944 Free France '
           '(1940) and the CFLN (1943) governed colonial territory. Ends 1958: the constitution of 4 October 1958 founded the Fifth Republic.')
          if FRANCE_4 == 1944 else
          ('French Republic under the constitution of 27 October 1946 (Fourth Republic). The Provisional Government (1944–1946) is not counted as '
           'part of it. Ends 1958: the constitution of 4 October 1958 founded the Fifth Republic.'),
          ('法兰西共和国，始于临时政府（GPRF）：法兰西民族解放委员会于1944年6月3日在阿尔及尔组成，同年8月底迁入巴黎。临时政府宣称共和国从未中断并宣布维希法令无效，'
           '但未恢复1875年宪法性法律（1945年10月公投否决），故不延续第三共和国（§3.3第3条）。1946年10月27日宪法建立第四共和国，为临时政府所建共和国之一阶段（v1.9）。'
           '1944年前自由法国（1940年）与法兰西民族解放委员会（1943年）治理殖民地领土。1958年终：1958年10月4日宪法建立第五共和国。')
          if FRANCE_4 == 1944 else
          '法兰西共和国，依1946年10月27日宪法（第四共和国）。临时政府（1944—1946年）不计入。1958年终：1958年10月4日宪法建立第五共和国。'),
    FR5: ('French Republic under the constitution of 4 October 1958 (Fifth Republic), drafted by de Gaulle’s government after the crisis of May 1958; '
          'semi-presidential (A.3: president only). René Coty remained president until 8 January 1959.',
          '法兰西共和国，依1958年10月4日宪法（第五共和国），由1958年5月危机后之戴高乐政府起草；半总统制（A.3：仅录总统）。勒内·科蒂留任总统至1959年1月8日。'),
    FIN: ('Finland, from the Senate’s declaration of independence (6 December 1917; recognised by Soviet Russia on 4 January 1918). Civil war '
          'January–May 1918. Until the Constitution Act of 17 July 1919 the state form was unsettled: the Swedish-era Instrument of Government (1772) '
          'stayed in force, supreme power passed to regents (Svinhufvud, Mannerheim), and Frederick Charles of Hesse, elected king on 9 October 1918, '
          'renounced on 14 December without ever reigning. No monarchy took effect, so the republic of 1919 is a phase of the state founded in 1917 '
          '(v1.9; cf. Greece 1973 in S48 D5).' if FINLAND == 'one' else
          'Finland, from the Senate’s declaration of independence (6 December 1917), under the Swedish-era Instrument of Government (1772) with '
          'regents and an elected king who never reigned (Frederick Charles of Hesse, 9 October – 14 December 1918). Ends 1919: republican Constitution '
          'Act of 17 July 1919 (R1).',
          '芬兰，始于参议院宣布独立（1917年12月6日；1918年1月4日苏俄承认）。1918年1—5月内战。至1919年7月17日宪法，国体未定：瑞典时代1772年政府组织法仍然有效，'
          '最高权力先后由摄政（斯文胡武德、曼纳海姆）行使；黑森的弗里德里希·卡尔于1918年10月9日当选国王，12月14日放弃，未曾即位。君主制从未生效，故1919年共和国为'
          '1917年所建国家之一阶段（v1.9；参见S48 D5希腊1973年）。' if FINLAND == 'one' else
          '芬兰，始于参议院宣布独立（1917年12月6日），沿用瑞典时代1772年政府组织法，设摄政，并选出未曾即位之国王（黑森的弗里德里希·卡尔，1918年10月9日—12月14日）。'
          '1919年终：1919年7月17日共和政体宪法（R1）。'),
    ISK: ('Kingdom of Iceland, a sovereign state in personal union with Denmark under the Danish–Icelandic Act of Union (1 December 1918). Denmark '
          'conducted its foreign affairs on its behalf and guarded its fisheries, which goes to the 2.14 I2 review with the dominions. After the German '
          'occupation of Denmark (April 1940) the Althing took over the king’s powers and foreign affairs; Sveinn Björnsson was regent from 1941. Ends '
          '1944: republic proclaimed at Þingvellir on 17 June 1944 (R1).',
          '冰岛王国，依丹冰联合法（1918年12月1日）为与丹麦共主之主权国家。丹麦代其处理外交并护卫渔区，此点与自治领一并列入2.14之I2复核。德国占领丹麦（1940年4月）后，'
          '阿尔廷议会接掌国王职权与外交；1941年起斯韦因·比约恩松任摄政。1944年终：1944年6月17日于议会平原宣布成立共和国（R1）。'),
    ISR: ('Republic of Iceland, proclaimed at Þingvellir on 17 June 1944 after the referendum of May 1944 ended the union with Denmark (R1). The '
          'British and American occupation (1940–1945, by agreement from 1941) left the Icelandic government in place: not a gap.',
          '冰岛共和国，1944年5月公投终止与丹麦之联合后，于6月17日在议会平原宣布成立（R1）。英美驻军（1940—1945年，1941年起依协定）期间冰岛政府照常运作：不构成中断。'),
    WEI: (('German Reich (Deutsches Reich): the state of the Weimar Republic and of Nazi Germany. The November Revolution (9 November 1918) ended the '
           'monarchy (R1); Weimar constitution of 11 August 1919. The Nazi seizure of power (Hitler chancellor 30 January 1933, Enabling Act 24 March '
           '1933), the abolition of the Länder (1934) and the fusion of the presidency with the chancellorship (August 1934) changed the regime but not '
           'the state: the Weimar constitution was never repealed, and a republic continues through one-party rule (v1.9, as Portugal 1926–1974). '
           'Annexed Austria and the Sudetenland (1938). Ends 1945: unconditional surrender (8 May) and the Allied assumption of supreme authority '
           '(Berlin Declaration, 5 June 1945); the Flensburg government was arrested on 23 May.') if GERMANY == 'merge' else
          ('German Reich under the Weimar Republic, from the November Revolution (9 November 1918; R1); Weimar constitution of 11 August 1919. Ends '
           '1933: the Nazi seizure of power (Hitler chancellor 30 January, Enabling Act 24 March 1933).'),
          ('德意志国（Deutsches Reich）：魏玛共和国与纳粹德国时期之国家。十一月革命（1918年11月9日）终结君主制（R1）；1919年8月11日魏玛宪法。纳粹夺权（1933年1月30日'
           '希特勒任总理，3月24日授权法）、废除各邦（1934年）及总统与总理职权合并（1934年8月）改变的是政体而非国家：魏玛宪法从未废止，共和国经一党统治而延续（v1.9，'
           '同葡萄牙1926—1974年）。1938年吞并奥地利与苏台德。1945年终：无条件投降（5月8日），盟国接管最高权力（1945年6月5日柏林宣言）；弗伦斯堡政府于5月23日被捕。')
          if GERMANY == 'merge' else
          '魏玛共和国时期之德意志国，始于十一月革命（1918年11月9日；R1）；1919年8月11日魏玛宪法。1933年终：纳粹夺权（1月30日希特勒任总理，3月24日授权法）。'),
    NAZ: ('Nazi Germany, from Hitler’s appointment as chancellor (30 January 1933) and the Enabling Act (24 March 1933). Ends 1945: unconditional '
          'surrender (8 May) and the Berlin Declaration (5 June 1945).',
          '纳粹德国，始于希特勒任总理（1933年1月30日）与授权法（1933年3月24日）。1945年终：无条件投降（5月8日）与柏林宣言（1945年6月5日）。'),
    CS1: (('Czechoslovak Republic, proclaimed in Prague on 28 October 1918 (constitution of 29 February 1920). After the Munich Agreement (30 September '
           '1938) it lost the Sudetenland and border districts to Germany, Poland and Hungary and was federalised as the Czecho-Slovak Republic '
           '(constitutional laws of November 1938): territorial loss and constitutional amendment, so the Second Republic is a phase (§3.2, v1.9). '
           'Ends 1939: Slovakia declared independence on 14 March and Germany occupied Bohemia and Moravia on 15 March 1939; Beneš’s government in '
           'exile in London held no territory (S47 convention).') if CZ_1939 else
          ('Czechoslovak Republic, proclaimed in Prague on 28 October 1918 (constitution of 29 February 1920). Ends 1938: the Munich Agreement '
           '(30 September 1938).'),
          ('捷克斯洛伐克共和国，1918年10月28日于布拉格宣布成立（1920年2月29日宪法）。慕尼黑协定（1938年9月30日）后丧失苏台德及边境地区予德国、波兰与匈牙利，'
           '并依1938年11月宪法性法律改为联邦制的捷克—斯洛伐克共和国：属领土丧失与修宪，第二共和国为一阶段（§3.2，v1.9）。1939年终：斯洛伐克于3月14日宣布独立，'
           '德国于1939年3月15日占领波希米亚与摩拉维亚；贝奈斯之伦敦流亡政府无领土（S47惯例）。') if CZ_1939 else
          '捷克斯洛伐克共和国，1918年10月28日于布拉格宣布成立（1920年2月29日宪法）。1938年终：慕尼黑协定（1938年9月30日）。'),
    CS3: ('Czechoslovak Republic restored in 1945 (Košice programme, April 1945; Beneš back in Prague in May) with the 1920 constitution, but counted '
          'as a new (Third) republic by historiography and under the National Front: a new polity, as named in §3.3 criterion 4. Ends 1948: communist '
          'coup of 25 February 1948 (v1.14 (3)).',
          '捷克斯洛伐克共和国于1945年恢复（1945年4月科希策纲领；5月贝奈斯返回布拉格），沿用1920年宪法，但史学视为新的（第三）共和国，并行民族阵线体制：依§3.3第4条'
          '（标准明列）为新政体。1948年终：1948年2月25日共产党政变（v1.14 (3)）。'),
    CSS: (('Communist Czechoslovakia from the coup of 25 February 1948. The founding regime built the party-state step by step: the Ninth-of-May '
           'Constitution (1948), then the constitution of 1960, which renamed the state Czechoslovak Socialist Republic and wrote the party’s leading '
           'role into Article 4 (v1.14 (3)); federation of the Czech and Slovak socialist republics from 1969. Ends 1989: the Federal Assembly repealed '
           'Article 4 on 29 November 1989 during the Velvet Revolution (v1.14 (1)).') if CSSR_END == 1989 else
          ('Communist Czechoslovakia from the coup of 25 February 1948 (v1.14 (3)); constitution of 1960 (leading role, Article 4). Ends 1990: '
           'renamed Czech and Slovak Federative Republic (April 1990).'),
          ('1948年2月25日政变以来之共产党捷克斯洛伐克。建国政权逐步建立党国体制：1948年五月九日宪法，继以1960年宪法，改国名为捷克斯洛伐克社会主义共和国并以第4条确立'
           '共产党领导地位（v1.14 (3)）；1969年起为捷克与斯洛伐克两个社会主义共和国之联邦。1989年终：天鹅绒革命中联邦议会于1989年11月29日废除第4条（v1.14 (1)）。')
          if CSSR_END == 1989 else
          '1948年2月25日政变以来之共产党捷克斯洛伐克（v1.14 (3)）；1960年宪法（第4条领导地位）。1990年终：1990年4月更名为捷克和斯洛伐克联邦共和国。'),
    CSF: ('Czechoslovakia after the repeal of the party’s leading role (29 November 1989); Havel elected president on 29 December 1989; renamed '
          'Czechoslovak Federative Republic (29 March 1990) and Czech and Slovak Federative Republic (23 April 1990); free elections in June 1990. '
          'Ends 1992: dissolved by the constitutional act of 25 November 1992, at midnight on 31 December 1992.',
          '共产党领导地位废除（1989年11月29日）后之捷克斯洛伐克；1989年12月29日哈维尔当选总统；1990年3月29日更名捷克斯洛伐克联邦共和国，4月23日更名捷克和斯洛伐克'
          '联邦共和国；1990年6月自由选举。1992年终：依1992年11月25日宪法性法律，于1992年12月31日午夜解体。'),
    CZE: ('Czech Republic, one of the two successor states of Czechoslovakia, from 1 January 1993 (constitution of 16 December 1992).',
          '捷克共和国，捷克斯洛伐克两个继承国之一，始于1993年1月1日（1992年12月16日宪法）。'),
    SVK: ('Slovak Republic, independent from 1 January 1993 (constitution of 1 September 1992). The Slovak State of 1939–1945 is not in the data '
          '(I2; Stage 7 candidate).', '斯洛伐克共和国，1993年1月1日独立（1992年9月1日宪法）。1939—1945年之斯洛伐克国未收录（I2；第七阶段候选）。'),
    PL2: ('Republic of Poland (Second Republic), from the Regency Council’s transfer of authority to Piłsudski (11–14 November 1918); constitutions of '
          '1921 and 1935; the May Coup (1926) and the Sanacja regime are phases (v1.9). Ends 1939: German and Soviet invasion (September 1939); the '
          'government in exile (Angers, then London) held no territory (S47 convention) and passed its insignia to President Wałęsa in December 1990.',
          '波兰共和国（第二共和国），始于摄政委员会向毕苏斯基移交权力（1918年11月11—14日）；1921年与1935年宪法；五月政变（1926年）及萨纳齐亚政权为阶段（v1.9）。'
          '1939年终：德苏入侵（1939年9月）；流亡政府（昂热，后伦敦）无领土（S47惯例），1990年12月将总统权标移交瓦文萨。'),
    PRL: (('Communist Poland, from the Polish Committee of National Liberation (PKWN; manifesto of 22 July 1944), the new regime’s first government on '
           'Polish soil. The Provisional Government (1 January 1945), the Provisional Government of National Unity (June 1945), the Small Constitution '
           '(1947) and the constitution of 22 July 1952, which introduced the name Polish People’s Republic, are steps of the founding regime (v1.14 (3), '
           'as Yugoslavia 1943 and Albania 1944 in S48 D4). Ends 1989: the amendment of 29 December 1989 removed the party’s leading role and renamed the '
           'state Republic of Poland (v1.14 (1)).') if POLAND_PRL != 1947 else
          ('Communist Poland from the Small Constitution (1947); name Polish People’s Republic from 1952 (v1.14 (3)). Ends 1989: amendment of 29 '
           'December 1989 (v1.14 (1)).'),
          ('共产党波兰，始于波兰民族解放委员会（PKWN；1944年7月22日宣言），即新政权在波兰境内之首个政府。临时政府（1945年1月1日）、民族团结临时政府（1945年6月）、'
           '小宪法（1947年）及启用“波兰人民共和国”国名之1952年7月22日宪法，均为建国政权之步骤（v1.14 (3)，同S48 D4南斯拉夫1943年、阿尔巴尼亚1944年）。1989年终：'
           '1989年12月29日修宪删除党的领导地位并改国名为波兰共和国（v1.14 (1)）。') if POLAND_PRL != 1947 else
          '共产党波兰，始于1947年小宪法；1952年起称波兰人民共和国（v1.14 (3)）。1989年终：1989年12月29日修宪（v1.14 (1)）。'),
    PL3: ('Republic of Poland (Third Republic), from the amendment of 29 December 1989 (in force 31 December), after the Round Table and the partly free '
          'elections of June 1989; constitution of 1997.',
          '波兰共和国（第三共和国），始于1989年12月29日修宪（12月31日生效），此前有圆桌会议与1989年6月半自由选举；1997年宪法。'),
    AT1: (('Republic of German-Austria, proclaimed by the Provisional National Assembly on 12 November 1918 (State Council government from 30 October); '
           'renamed Republic of Austria under the Treaty of Saint-Germain (October 1919); federal constitution of 1920. ' if AUSTRIA_START == 1918 else
           'Republic of Austria, from the Treaty of Saint-Germain (1919); German-Austria (12 November 1918) is its nominal start; federal constitution '
           'of 1920. ') +
          ('From March 1933 Dollfuss governed without parliament; the corporatist constitution of 1 May 1934 created the Federal State of Austria under '
           'the same president, a change of regime within the same republic (v1.9, as Portugal 1933). Ends 1938: annexed by Germany (Anschluss, 13 March '
           '1938).' if AUSTRIA_1934 == 'merge' else
           'Ends 1934: the corporatist constitution of 1 May 1934 (Federal State of Austria).'),
          ('德意志奥地利共和国，1918年11月12日由临时国民议会宣布成立（10月30日起由国务委员会执政）；依圣日耳曼条约（1919年10月）更名奥地利共和国；1920年联邦宪法。'
           if AUSTRIA_START == 1918 else '奥地利共和国，始于圣日耳曼条约（1919年）；德意志奥地利（1918年11月12日）为名义起始；1920年联邦宪法。') +
          ('1933年3月起陶尔斐斯不经议会执政；1934年5月1日职团宪法建立奥地利联邦国，总统未变，为同一共和国之政体变更（v1.9，同葡萄牙1933年）。1938年终：被德国吞并'
           '（德奥合并，1938年3月13日）。' if AUSTRIA_1934 == 'merge' else '1934年终：1934年5月1日职团宪法（奥地利联邦国）。')),
    ATF: ('Federal State of Austria (Bundesstaat Österreich), from the corporatist constitution of 1 May 1934. Ends 1938: Anschluss (13 March 1938).',
          '奥地利联邦国，始于1934年5月1日职团宪法。1938年终：德奥合并（1938年3月13日）。'),
    AT2: ('Republic of Austria (Second Republic), from the declaration of independence of 27 April 1945 by Renner’s provisional government; the 1920/1929 '
          'constitution was restored, but historiography counts a new republic (a new polity, as named in §3.3 criterion 4). Under four-power occupation '
          'until the State Treaty (1955); the Allied Commission’s control is on the 2.14 I2 list.',
          '奥地利共和国（第二共和国），始于伦纳临时政府1945年4月27日独立宣言；恢复1920/1929年宪法，但史学视为新共和国（依§3.3第4条明列为新政体）。至1955年国家条约'
          '前处于四国占领下；盟国委员会之管控列入2.14之I2复核。'),
    HUK: ('Kingdom of Hungary restored by Act I of 1920 (1 March 1920), with Miklós Horthy as regent and the throne left vacant (the Habsburgs were '
          'dethroned in 1921). A new polity, not P00367 (ended 1849): §3.3 fails (no returning house; 71 years). German occupation from March 1944; after '
          'Horthy was deposed (16 October 1944) Szálasi’s Arrow Cross government, installed by Germany, held a shrinking western part, while the '
          'Provisional National Government (Debrecen, 22 December 1944) continued the kingdom’s institutions under Soviet occupation; no gap of a year. '
          'Ends 1946: republic proclaimed by Act I of 1946 (1 February 1946, R1).',
          '匈牙利王国依1920年第一号法律（1920年3月1日）恢复，霍尔蒂·米克洛什任摄政，王位虚悬（1921年废黜哈布斯堡家族）。为新政体而非P00367（1849年终）：不符§3.3'
          '（无王室复位；相隔71年）。1944年3月起德国占领；霍尔蒂被废（1944年10月16日）后，德国扶植之萨拉希箭十字党政府控制日益缩小的西部，而德布勒森临时国民政府'
          '（1944年12月22日）于苏联占领下延续王国体制；无满一年之中断。1946年终：1946年第一号法律宣布共和国（1946年2月1日，R1）。'),
    HU2: ('Republic of Hungary, proclaimed by Act I of 1946 (1 February 1946; R1); a coalition republic whose control the communists took from 1947. '
          'Ends 1949: the constitution of 20 August 1949 redefined it as the Hungarian People’s Republic on the Soviet model (v1.14 (2)).',
          '匈牙利共和国，依1946年第一号法律宣布成立（1946年2月1日；R1）；联合政府共和国，1947年起为共产党所控。1949年终：1949年8月20日宪法按苏联模式将其重新界定为'
          '匈牙利人民共和国（v1.14 (2)）。'),
    HPR: ('Hungarian People’s Republic, from the constitution of 20 August 1949, a Soviet-model constitution of a “state of workers and working peasants” '
          'imposed on the existing republic (v1.14 (2); the party’s leading role was written in only by the amendment of 1972, so this is a borderline '
          'case judged on the 1949 constitution’s self-definition). Revolution and Soviet intervention 1956. Ends 1989: the amended constitution of 23 '
          'October 1989 proclaimed the Republic of Hungary and dropped the party’s leading role (v1.14 (1)).',
          '匈牙利人民共和国，始于1949年8月20日宪法——强加于既有共和国之苏联模式“工人和劳动农民国家”宪法（v1.14 (2)；党的领导地位至1972年修宪方写入，属边缘个案，'
          '依1949年宪法之自我界定判断）。1956年革命与苏联干预。1989年终：1989年10月23日修订宪法宣布匈牙利共和国并删除党的领导地位（v1.14 (1)）。'),
    HU3: ('Republic of Hungary (Third Republic), proclaimed on 23 October 1989 under the amended constitution; Fundamental Law of 2012 (name: Hungary). '
          'After Tisza’s victory in April 2026 the Magyar government announced a new constitution.',
          '匈牙利共和国（第三共和国），1989年10月23日依修订宪法宣布成立；2012年基本法（国名：匈牙利）。2026年4月蒂萨党胜选后，马扎尔政府宣布将制定新宪法。'),
    GDRp: (('German Democratic Republic, founded on 7 October 1949 in the Soviet occupation zone; the SED’s leading role was written into the constitution '
            'in 1968. Ends 1989: the Volkskammer deleted the SED’s leading role from Article 1 on 1 December 1989 (v1.14 (1)).') if GDR == 'split' else
           ('German Democratic Republic, founded on 7 October 1949 in the Soviet occupation zone; the SED’s leading role was written into the constitution '
            'in 1968 and deleted on 1 December 1989. The last ten months (free elections of 18 March 1990, de Maizière government) are a final phase: '
            'a successor of under a year is not recorded separately (I3). Ends 1990: acceded to the Federal Republic (3 October 1990).'),
           ('德意志民主共和国，1949年10月7日于苏占区成立；1968年宪法写入统一社会党领导地位。1989年终：1989年12月1日人民议院自宪法第1条删除统一社会党领导地位'
            '（v1.14 (1)）。') if GDR == 'split' else
           ('德意志民主共和国，1949年10月7日于苏占区成立；1968年宪法写入统一社会党领导地位，1989年12月1日删除。最后十个月（1990年3月18日自由选举、德梅齐埃政府）'
            '为末阶段：不足一年之后继政体不单列（I3）。1990年终：加入联邦德国（1990年10月3日）。')),
    FRG: ('Federal Republic of Germany, from the Basic Law (23 May 1949) in the three western zones; the Occupation Statute limited its sovereignty until '
          '1955 (Paris Agreements; on the 2.14 I2 list). The accession of the GDR (3 October 1990) enlarged the same state (§3.2).',
          '德意志联邦共和国，始于基本法（1949年5月23日），于西方三占区成立；占领法规限制其主权至1955年（巴黎协定；列入2.14之I2复核）。民主德国加入（1990年10月3日）'
          '为同一国家之扩大（§3.2）。'),
}
if 'gdr' in NEW:
    NOTE[NEW['gdr']] = ('German Democratic Republic after the SED’s leading role was deleted (1 December 1989): Modrow government and Round Table, free '
                        'elections on 18 March 1990, de Maizière government, monetary union (1 July 1990) and the Unification Treaty. About ten months, '
                        'close to I3’s “about one year”. Ends 1990: acceded to the Federal Republic under Article 23 of the Basic Law (3 October 1990).',
                        '统一社会党领导地位删除（1989年12月1日）后之德意志民主共和国：莫德罗政府与圆桌会议，1990年3月18日自由选举，德梅齐埃政府，货币联盟（1990年7月1日）'
                        '与统一条约。约十个月，接近I3“约一年”之下限。1990年终：依基本法第23条加入联邦德国（1990年10月3日）。')
if 'finrep' in NEW:
    NOTE[NEW['finrep']] = ('Republic of Finland, from the Constitution Act of 17 July 1919 (R1).', '芬兰共和国，始于1919年7月17日宪法（R1）。')
if 'vichy' in NEW:
    NOTE[NEW['vichy']] = ('French State (Vichy France), from the full powers voted to Pétain (10 July 1940). It kept its own army, fleet, empire and diplomatic '
                          'relations (the United States until November 1942). Ends 1942: Germany occupied the free zone (11 November 1942) and the '
                          'Armistice Army was disbanded; nominally continued until the liberation (August 1944) and at Sigmaringen until April 1945. I2 '
                          '(client state) to be reviewed at 2.14.',
                          '法兰西国（维希法国），始于国民议会授予贝当全权（1940年7月10日）。保有本国军队、舰队、殖民帝国与外交关系（美国至1942年11月）。1942年终：德国占领自由区'
                          '（1942年11月11日），停战军解散；名义上延续至解放（1944年8月），并在西格马林根延续至1945年4月。I2（附庸国）待2.14复核。')

if NOTES:
    live = alive()
    for pid, (en, zh) in NOTE.items():
        if pid in live:
            span(pid, 1, note_en=en, note_zh=zh)
    for pid in [p for p in B5 + list(NEW.values()) if p in live]:
        for s in d.spans(pid):
            if s['source'] != W:
                span(pid, int(s['span_no']))

    def nm(pid, t, en, zh, a='', b='', **kw):
        if pid in live:
            d.add_name(pid, t, en, zh, start=a, end=b, source=W, **kw)
    nm(IFS, 'official', 'Irish Free State', '爱尔兰自由邦', note_en='Saorstát Éireann', note_zh='爱尔兰语 Saorstát Éireann')
    nm(IRL, 'official', 'Ireland', '爱尔兰', note_en='Éire (Article 4 of the constitution)', note_zh='爱尔兰语 Éire（宪法第4条）')
    nm(IRL, 'conventional', 'Republic of Ireland', '爱尔兰共和国', 1949, '', note_en='Description of the state (Republic of Ireland Act 1948)',
       note_zh='国家之法定描述（1948年《爱尔兰共和国法》）')
    nm(FR4, 'official', 'French Republic', '法兰西共和国')
    if FRANCE_4 == 1944:
        nm(FR4, 'historiographic', 'Provisional Government of the French Republic', '法兰西共和国临时政府', 1944, 1946)
        nm(FR4, 'historiographic', 'French Fourth Republic', '法兰西第四共和国', 1946, 1958)
    nm(FR5, 'official', 'French Republic', '法兰西共和国')
    nm(FR5, 'historiographic', 'French Fifth Republic', '法兰西第五共和国')
    nm(FIN, 'official', 'Republic of Finland', '芬兰共和国', 1919, '', note_en='Suomen tasavalta / Republiken Finland', note_zh='芬兰语 Suomen tasavalta')
    if FINLAND == 'one':
        nm(FIN, 'historiographic', 'Kingdom of Finland', '芬兰王国', 1918, 1918, note_en='The monarchy voted in 1918; the elected king never reigned',
           note_zh='1918年议决之君主制；当选国王未曾即位')
    if 'finrep' in NEW:
        nm(NEW['finrep'], 'official', 'Republic of Finland', '芬兰共和国')
    nm(ISK, 'official', 'Kingdom of Iceland', '冰岛王国', note_en='Konungsríkið Ísland', note_zh='冰岛语 Konungsríkið Ísland')
    nm(ISR, 'official', 'Iceland', '冰岛', note_en='Ísland', note_zh='冰岛语 Ísland')
    nm(ISR, 'alternative', 'Republic of Iceland', '冰岛共和国', note_en='Lýðveldið Ísland', note_zh='冰岛语 Lýðveldið Ísland')
    if GERMANY == 'merge':
        nm(WEI, 'official', 'German Reich', '德意志国', 1918, 1943, note_en='Deutsches Reich', note_zh='德语 Deutsches Reich')
        nm(WEI, 'official', 'Greater German Reich', '大德意志国', 1943, 1945, note_en='Großdeutsches Reich, by decree of June 1943',
           note_zh='德语 Großdeutsches Reich，1943年6月令')
        nm(WEI, 'historiographic', 'Weimar Republic', '魏玛共和国', 1918, 1933)
        nm(WEI, 'historiographic', 'Nazi Germany', '纳粹德国', 1933, 1945, note_en='Also “Third Reich”', note_zh='亦称“第三帝国”')
    else:
        nm(WEI, 'official', 'German Reich', '德意志国', note_en='Deutsches Reich', note_zh='德语 Deutsches Reich')
        nm(NAZ, 'official', 'German Reich', '德意志国', 1933, 1943, note_en='Deutsches Reich', note_zh='德语 Deutsches Reich')
        nm(NAZ, 'official', 'Greater German Reich', '大德意志国', 1943, 1945)
        nm(NAZ, 'historiographic', 'Third Reich', '第三帝国')
    if AUSTRIA_START == 1918:
        nm(AT1, 'official', 'Republic of German-Austria', '德意志奥地利共和国', 1918, 1919, note_en='Republik Deutschösterreich', note_zh='德语 Republik Deutschösterreich')
    nm(AT1, 'official', 'Republic of Austria', '奥地利共和国', 1919, 1934)
    if AUSTRIA_1934 == 'merge':
        nm(AT1, 'official', 'Federal State of Austria', '奥地利联邦国', 1934, 1938, note_en='Bundesstaat Österreich', note_zh='德语 Bundesstaat Österreich')
        nm(AT1, 'historiographic', 'Austrofascist corporate state', '奥地利法西斯职团国家', 1934, 1938, note_en='Ständestaat', note_zh='德语 Ständestaat')
    else:
        nm(ATF, 'official', 'Federal State of Austria', '奥地利联邦国', note_en='Bundesstaat Österreich', note_zh='德语 Bundesstaat Österreich')
    nm(AT2, 'official', 'Republic of Austria', '奥地利共和国')
    nm(CS1, 'official', 'Czechoslovak Republic', '捷克斯洛伐克共和国', 1918, 1938)
    nm(CS1, 'historiographic', 'First Czechoslovak Republic', '捷克斯洛伐克第一共和国', 1918, 1938)
    if CZ_1939:
        nm(CS1, 'official', 'Czecho-Slovak Republic', '捷克—斯洛伐克共和国', 1938, 1939, note_en='Česko-Slovenská republika', note_zh='捷克语 Česko-Slovenská republika')
        nm(CS1, 'historiographic', 'Second Czechoslovak Republic', '捷克斯洛伐克第二共和国', 1938, 1939)
    nm(CS3, 'official', 'Czechoslovak Republic', '捷克斯洛伐克共和国')
    nm(CSS, 'official', 'Czechoslovak Republic', '捷克斯洛伐克共和国', 1948, 1960)
    nm(CSS, 'official', 'Czechoslovak Socialist Republic', '捷克斯洛伐克社会主义共和国', 1960, CSSR_END)
    if CSSR_END == 1989:
        nm(CSF, 'official', 'Czechoslovak Socialist Republic', '捷克斯洛伐克社会主义共和国', 1989, 1990, note_en='Name kept until 29 March 1990',
           note_zh='沿用至1990年3月29日')
    nm(CSF, 'official', 'Czechoslovak Federative Republic', '捷克斯洛伐克联邦共和国', 1990, 1990, note_en='29 March – 23 April 1990', note_zh='1990年3月29日—4月23日')
    nm(CSF, 'official', 'Czech and Slovak Federative Republic', '捷克和斯洛伐克联邦共和国', 1990, 1992)
    nm(CZE, 'official', 'Czech Republic', '捷克共和国')
    nm(CZE, 'alternative', 'Czechia', '捷克', 2016, '', note_en='Official short name registered with the UN (2016)', note_zh='2016年于联合国登记之官方简称')
    nm(SVK, 'official', 'Slovak Republic', '斯洛伐克共和国')
    nm(PL2, 'official', 'Republic of Poland', '波兰共和国', note_en='Rzeczpospolita Polska', note_zh='波兰语 Rzeczpospolita Polska')
    nm(PL2, 'historiographic', 'Second Polish Republic', '波兰第二共和国')
    nm(PRL, 'official', 'Republic of Poland', '波兰共和国', POLAND_PRL, 1952, note_en='Rzeczpospolita Polska', note_zh='波兰语 Rzeczpospolita Polska')
    nm(PRL, 'official', 'Polish People’s Republic', '波兰人民共和国', 1952, 1989, note_en='Polska Rzeczpospolita Ludowa', note_zh='波兰语 Polska Rzeczpospolita Ludowa')
    nm(PL3, 'official', 'Republic of Poland', '波兰共和国')
    nm(PL3, 'historiographic', 'Third Polish Republic', '波兰第三共和国')
    nm(HUK, 'official', 'Kingdom of Hungary', '匈牙利王国', note_en='Magyar Királyság', note_zh='匈牙利语 Magyar Királyság')
    nm(HUK, 'historiographic', 'Horthy era', '霍尔蒂时代', 1920, 1944)
    nm(HU2, 'official', 'Republic of Hungary', '匈牙利共和国', note_en='Magyar Köztársaság', note_zh='匈牙利语 Magyar Köztársaság')
    nm(HPR, 'official', 'Hungarian People’s Republic', '匈牙利人民共和国', note_en='Magyar Népköztársaság', note_zh='匈牙利语 Magyar Népköztársaság')
    nm(HU3, 'official', 'Republic of Hungary', '匈牙利共和国', 1989, 2012)
    nm(HU3, 'official', 'Hungary', '匈牙利', 2012, '', note_en='Magyarország (Fundamental Law of 2012)', note_zh='匈牙利语 Magyarország（2012年基本法）')
    nm(GDRp, 'official', 'German Democratic Republic', '德意志民主共和国', note_en='Deutsche Demokratische Republik', note_zh='德语 Deutsche Demokratische Republik')
    if 'gdr' in NEW:
        nm(NEW['gdr'], 'official', 'German Democratic Republic', '德意志民主共和国')
    nm(FRG, 'official', 'Federal Republic of Germany', '德意志联邦共和国', note_en='Bundesrepublik Deutschland', note_zh='德语 Bundesrepublik Deutschland')

    CODES = {WEI: 'DEU;POL;RUS;LTU;AUT;CZE;FRA;BEL;LUX;SVN' if GERMANY == 'merge' else 'DEU;POL;RUS;LTU', NAZ: 'DEU;POL;RUS;LTU;AUT;CZE;FRA;BEL;LUX;SVN',
             CS1: 'CZE;SVK;UKR', CS3: 'CZE;SVK', CSS: 'CZE;SVK', CSF: 'CZE;SVK', PL2: 'POL;UKR;BLR;LTU', HUK: 'HUN;SVK;UKR;ROU;SRB',
             FIN: 'FIN;RUS', IFS: 'IRL'}
    for pid, c in CODES.items():
        if pid in live:
            d.set_polity(pid, present_day_codes=c, source=W)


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




for pid in [p for p in B5 + list(NEW.values()) + [UK, DK] if p in alive()]:
    fit_ranges(pid, 'ranges follow the spans after S53')

d.save()
print('S53 done; polities:', len(d.t['polities']), 'unions:', len(d.t['unions']), 'lineages:', len(d.t['lineages']), 'new:', NEW)
