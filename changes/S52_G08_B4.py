"""S52 — Stage 2.11, regional pass G08 West, North and Central Europe, batch B4: polities starting 1800–1913 (30 sheet rows).

France (First Empire to Third Republic), the Low Countries (Kingdom of Holland, United Kingdom of the Netherlands / Kingdom of the
Netherlands, Belgium, Luxembourg), Monaco, the United Kingdom, Denmark and Norway, Switzerland (Valais Republic, Swiss
Confederation 1848), the German states (Electorate of Hesse, Nassau, Baden, Hesse-Darmstadt, Bavaria, Saxony, Württemberg,
Hanover, Mecklenburg-Schwerin), the Duchy of Warsaw, the Austrian Empire, Austria-Hungary and the German Empire; plus the Swiss
Confederation of 1803–1848 (missing from the data) and the personal unions of the period. Spans checked against English Wikipedia.
Rules: v1.7 (title changes), §3.2 (territorial loss, personal unions v1.15), §3.3/§3.3a (gaps; the S47 exile convention),
I5 with the HRE significance filter and the v1.18 nominal-start label, v1.9 (republics), R1.
Standards v1.19 (S52, Xuhui): a change of title starts a new polity only with a change of state form, a formal union of two polities, or a
new constitution enacted with it (R1 examples Russia 1721 and Great Britain → United Kingdom 1801 withdrawn).
Decisions are switches below (see notes/sessions/2026-11-07-S52-G08-B4.md). Values are the approved choices.

Run from the repo root:  python changes/S52_G08_B4.py   then  python scripts/validate.py
"""
import os, sys, json, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S52) -----------------------------------------------------------------------------------------
NOTES = True                  # D1: source and bilingual note on every B4 span; names; codes; founders; small fixes
DENMARK = 'merge'             # D2: 'merge' = Kingdom of Denmark (1814–) folded into P00409 (936–): the loss of Norway (Kiel 1814)
                              #     is a territorial loss and the 1849 constitution a change of government type (§3.2, v1.4;
                              #     S50 D2 reasoning); 'separate' = status quo
ELECTORS = 'merge'            # D3: 'merge' = the Kingdoms of Bavaria and Saxony (1806) folded into the electorates (v1.7: the same
                              #     state and house took a royal title, as Prussia 1701); 'separate' = status quo
SAXONY_GAP = True             # D4: True = gap 1813–1815 (king a Prussian prisoner after Leipzig; Russian, then Prussian
                              #     government-general until the Congress of Vienna returned him, June 1815; S47 convention)
HANOVER = 'merge'             # D5: 'merge' = Kingdom of Hanover folded into the Electorate of Brunswick-Lüneburg; gap 1803–1813
                              #     (French occupation, Westphalia); the electorate was restored in Nov 1813 and raised to a kingdom
                              #     in Oct 1814 (§3.3 at the restoration, then v1.7); 'separate' = status quo + restoration_of
HESSE_GAP = True              # D6: True = Electorate of Hesse gap 1806–1813 (French occupation Nov 1806, Kingdom of Westphalia;
                              #     the elector in exile, restored 21 Nov 1813)
FILTER_STARTS = True          # D7: HRE filter applied to the 1803 electors: Württemberg and Baden from 1803 (electoral dignity,
                              #     as Hesse 1803); Mecklenburg-Schwerin from 1806 (sovereign at the end of the Empire; grand duke
                              #     1815, v1.7); nominal-start labels (v1.18) also for Hesse-Kassel and Hesse-Darmstadt
NETHERLANDS = 1813            # D8: 1813 = United Kingdom of the Netherlands (1815) and Kingdom of the Netherlands (1839) one polity
                              #     from the Sovereign Principality (Dec 1813); 1839 = recognition of Belgium (territorial loss);
                              #     1815 = merge without the principality; 'separate' = status quo
UK = 'merge1707'              # D9: 'merge1707' = Kingdom of Great Britain (1707), UK of GB and Ireland (1801) and UK of GB and Northern
                              #     Ireland (1922) one polity 1707– (Xuhui, S52; v1.19): Ireland was not a polity of its own, so 1801 is
                              #     growth plus a new name, and 1922 is a territorial loss; 'merge' = 1801– only; 'separate' = status quo
FRANCE_1814 = True            # D10: True = First Empire ends 1814 (first abdication), Bourbon Restoration from 1814; the Hundred
                              #     Days (Mar–Jul 1815) are under a year (§3.3a, noted); False = keep 1815
AUSTRIA = 'merge'             # D11: 'merge' = Archduchy of Austria and Austrian Empire one polity 1453–1867 (Xuhui, S52; v1.19: the
                              #     patent of 1804 left the realms' constitutions unchanged; no new state form, union or constitution);
                              #     'separate' = status quo
NGC = 'merge'                 # D12: 'merge' = German Empire from 1867: the North German Confederation (federal state, constitution
                              #     1 July 1867) was renamed German Empire in 1871 when the southern states joined (v1.7, §3.2);
                              #     Prussia, Saxony and Mecklenburg-Schwerin end 1867; 'separate' = NGC its own polity 1867–1871
                              #     (members still end 1867); 'none' = status quo (members end 1871)
WARSAW_END = 1813             # D13: 1813 = Russian occupation (Warsaw taken Feb 1813; Provisional Supreme Council under a Russian
                              #     governor-general); nominally to 1815; 1815 = keep
SWISS_1803 = True             # D14: add the Swiss Confederation 1803–1848 (Mediation and Restoration; I5 v1.12 confederation)
UNIONS = True                 # D15: Sweden–Norway 1814–1905, Netherlands–Luxembourg 1815–1890, Saxony–Warsaw 1807–1813
WW2_GAPS = 'luxembourg'       # D16: 'luxembourg' = gap 1940–1944 (government in exile without territory; S47 convention); the
                              #     Dutch, Belgian and Norwegian governments in exile held overseas territory, Denmark's king and
                              #     administration stayed: no gap; 'all' = gaps also for the Netherlands 1940–1945, Belgium
                              #     1940–1944, Norway 1940–1945; 'none'
RELATIONS = True              # D17

d = Data('.', session='S52')
W = 'enwiki'

EMP1, HOL, MON, RES, UKN, LUX, JUL, BEL, NL = 'P00920', 'P00925', 'P00948', 'P00949', 'P00950', 'P00954', 'P00972', 'P00974', 'P00988'
FR2, EMP2, FR3, UK1, UK2, IFS = 'P01001', 'P01008', 'P01033', 'P00914', 'P01088', 'P01085'
DK, DKO, NOR, SWE = 'P00946', 'P00409', 'P00947', 'P00432'
VAL, CH, HEL = 'P00916', 'P01003', 'P00910'
HKS, AUE, AUA, NAS, BAD, HDA, KBV, KSX, WUR = 'P00918', 'P00921', 'P00726', 'P00928', 'P00929', 'P00930', 'P00931', 'P00932', 'P00933'
WAR, KHA, MEC, AH, GER, WEI = 'P00934', 'P00945', 'P00952', 'P01028', 'P01035', 'P01073'
BAV, SAX, BRL, PRU, FR1 = 'P00823', 'P00659', 'P00852', 'P00780', 'P00904'
B4 = [UK1, EMP1, HOL, MON, RES, UKN, LUX, JUL, BEL, NL, FR2, EMP2, FR3, DK, NOR, VAL, HKS, AUE, NAS, BAD, HDA, KBV, KSX, WUR, WAR,
      KHA, MEC, CH, AH, GER]
NEW = {}

# polity that carries each entity after the merges
DKp = DKO if DENMARK == 'merge' else DK
BAVp = BAV if ELECTORS == 'merge' else KBV
SAXp = SAX if ELECTORS == 'merge' else KSX
HANp = BRL if HANOVER == 'merge' else KHA
NLp = UKN if NETHERLANDS != 'separate' else NL
UKp = 'P00859' if UK == 'merge1707' else UK1
GB = 'P00859'
AUEp = AUA if AUSTRIA == 'merge' else AUE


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


# ---- D10 France 1814 --------------------------------------------------------------------------------------------------------
if FRANCE_1814:
    span(EMP1, end=1814)
    d.set_ruler(rid(EMP1, 'Napoleon Bonaparte', 1804), end=1814, source=W, reason='first abdication (6 April 1814)',
                note_en='Abdicated at Fontainebleau (6 April 1814); ruled again in the Hundred Days (20 March – 22 June 1815), '
                        'an interlude of under a year inside the Restoration span (§3.3a)',
                note_zh='1814年4月6日于枫丹白露退位；百日王朝（1815年3月20日—6月22日）复辟，不足一年，归入复辟王朝时段（§3.3a）')
    d.rename_ruler(rid(EMP1, 'Napoleon Bonaparte', 1804), alt_name_en='Napoleon I', alt_name_zh='拿破仑一世', source=W)
    span(RES, start=1814)
    d.set_ruler(rid(RES, 'Louis XVIII', 1815), start=1814, source=W, reason='First Restoration (Charter of 4 June 1814)',
                note_en='In exile at Ghent during the Hundred Days (1815)', note_zh='百日王朝期间流亡根特（1815年）')

# ---- D2 Denmark -------------------------------------------------------------------------------------------------------------
if DENMARK == 'merge':
    merge_into(DKO, DK, 'the loss of Norway (Treaty of Kiel, 1814) was a territorial loss of the same kingdom and house (§3.2)',
               '挪威之丧失（1814年基尔条约）为同一王国与王室之领土损失（§3.2）', 'one kingdom across 1814 (§3.2)')
    join_rows(DKO, 'Frederick VI', 1808, 1814, 'one reign across 1814 (merged polities)')
    d.set_polity(DKO, qualifier_en='', qualifier_zh='', founder_en='Gorm the Old', founder_zh='老戈姆', source=W)
    for p in d.phases(DKO):
        if p['start'] == '1761':
            d.set_phase(p['phase_id'], name_en='Reform, Napoleonic Wars and Loss of Norway', name_zh='改革、拿破仑战争与丧失挪威',
                        source=W, reason='the kingdom continues after 1814')

# ---- D3 electors -> kings ---------------------------------------------------------------------------------------------------
if ELECTORS == 'merge':
    merge_into(BAV, KBV, 'Maximilian IV Joseph, Elector of Bavaria, took the title King of Bavaria (1 January 1806): a change of title '
               'by the same state and house (v1.7), as Prussia 1701', '巴伐利亚选帝侯马克西米利安四世·约瑟夫称巴伐利亚国王（1806年1月1日）：'
               '同一国家与王室之称号变更（v1.7），同普鲁士1701年', 'one polity across the royal title of 1806 (v1.7)')
    d.set_polity(BAV, name_en='Kingdom of Bavaria', name_zh='巴伐利亚王国', present_day_codes='DEU;AUT;ITA', source=W)
    d.rename_ruler(rid(BAV, 'Maximilian IV Joseph', 1799), alt_name_en='Maximilian I Joseph', alt_name_zh='马克西米利安一世·约瑟夫', note_en='King of Bavaria from 1806 as Maximilian I Joseph', note_zh='1806年起称巴伐利亚国王马克西米利安一世·约瑟夫', source=W)
    d.rename_ruler(rid(BAV, 'Maximilian I Joseph', 1806), alt_name_en='Maximilian IV Joseph', alt_name_zh='马克西米利安四世·约瑟夫', note_en='Elector 1799–1806 as Maximilian IV Joseph', note_zh='1799—1806年为选帝侯马克西米利安四世·约瑟夫', source=W)
    merge_into(SAX, KSX, 'Frederick Augustus III, Elector of Saxony, took the title King of Saxony (Peace of Posen, 11 December 1806): '
               'a change of title by the same state and house (v1.7)', '萨克森选帝侯腓特烈·奥古斯特三世称萨克森国王（1806年12月11日波森和约）：'
               '同一国家与王室之称号变更（v1.7）', 'one polity across the royal title of 1806 (v1.7)')
    d.set_polity(SAX, name_en='Kingdom of Saxony', name_zh='萨克森王国', present_day_codes='DEU;POL', source=W)
    d.rename_ruler(rid(SAX, 'Frederick Augustus III', 1763), alt_name_en='Frederick Augustus I', alt_name_zh='腓特烈·奥古斯特一世', note_en='King of Saxony from 1806 as Frederick Augustus I', note_zh='1806年起称萨克森国王腓特烈·奥古斯特一世', source=W)
    d.rename_ruler(rid(SAX, 'Frederick Augustus I', 1806), alt_name_en='Frederick Augustus III', alt_name_zh='腓特烈·奥古斯特三世', note_en='Elector 1763–1806 as Frederick Augustus III; Duke of Warsaw 1807–1813', note_zh='1763—1806年为选帝侯腓特烈·奥古斯特三世；1807—1813年兼华沙公爵', source=W)

# ---- D4 Saxony 1813–1815 ------------------------------------------------------------------------------------------------------
if SAXONY_GAP:
    split_row(SAXp, 'Frederick Augustus I', 1806, 1813, 1815,
              'the king a prisoner after Leipzig (Oct 1813); Saxony under Russian, then Prussian administration until June 1815')
    d.add_gap(SAXp, last_year=1813, resume_year=1815, source=W,
              reason_en='Allied government-general after Leipzig (Repnin, then Prussia); the king a prisoner in Berlin and Friedrichsfelde')

# ---- D5 Hanover ---------------------------------------------------------------------------------------------------------------
if HANOVER == 'merge':
    d.merge(BRL, KHA, source=W,
            reason_en='the electorate was restored in November 1813 under the same house and title (§3.3, 10 years) and raised to '
                      'the Kingdom of Hanover at the Congress of Vienna (12 October 1814; v1.7)',
            reason_zh='选侯国于1813年11月以同一王室与称号复国（§3.3，相隔10年），于维也纳会议升为汉诺威王国（1814年10月12日；v1.7）')
    span(BRL, 2, start=1813)
    king(BRL, 'George III', '乔治三世', 1813, 1814, title='title.elector', why='electorate restored after Leipzig (November 1813)',
         note_en='King of the United Kingdom; restored as elector (Nov 1813), King of Hanover from 12 October 1814',
         note_zh='兼联合王国国王；1813年11月复为选帝侯，1814年10月12日起为汉诺威国王')
    d.set_polity(BRL, name_en='Kingdom of Hanover', name_zh='汉诺威王国', founder_en='Ernest Augustus', founder_zh='恩斯特·奥古斯特', source=W)
    phase_named(BRL, 1813, 'Restoration, Kingdom and Personal Union', '复国、王国与共主邦联')

# ---- D6 Electorate of Hesse 1806–1813 -----------------------------------------------------------------------------------------
if HESSE_GAP:
    d.set_ruler(rid(HKS, 'William I', 1803), end=1806, source=W, reason='French occupation (1 November 1806); the elector fled')
    d.add_gap(HKS, last_year=1806, resume_year=1813, source=W,
              reason_en='French occupation (Nov 1806) and the Kingdom of Westphalia (1807–1813); the elector in exile')
    phase_named(HKS, 1803, 'Electorate and Napoleonic Occupation', '选侯国与拿破仑占领')
    phase_named(HKS, 1813, 'Restoration', '复国')

# ---- D7 HRE filter starts -----------------------------------------------------------------------------------------------------
if FILTER_STARTS:
    span(WUR, start=1803)
    king(WUR, 'Frederick I', '腓特烈一世', 1803, 1806, title='title.elector', why='elector from the Imperial Recess (1803)',
         alt_name_en='Frederick II', alt_name_zh='腓特烈二世', note_en='Duke Frederick II from 1797; elector 1803; king 1806',
         note_zh='1797年起为公爵腓特烈二世；1803年为选帝侯；1806年称王')
    phase_named(WUR, 1803, 'Electorate and Napoleonic Kingdom', '选侯国与拿破仑时期王国')
    span(BAD, start=1803)
    king(BAD, 'Charles Frederick', '卡尔·弗里德里希', 1803, 1806, title='title.elector', why='elector from the Imperial Recess (1803)',
         note_en='Margrave from 1738 (of all Baden from 1771); elector 1803; grand duke 1806',
         note_zh='1738年起为边疆伯爵（1771年起领全巴登）；1803年为选帝侯；1806年为大公')
    phase_named(BAD, 1803, 'Electorate and Grand Duchy Foundation', '选侯国与大公国建立')
    span(MEC, start=1806)
    old, new = add_phase_at(MEC, 1815, 'Post-Napoleonic Restoration', '拿破仑战争后之复兴', 'grand duchy (Congress of Vienna)')
    d.set_phase(old, name_en='Occupation and the Confederation of the Rhine', name_zh='占领与莱茵邦联时期', source=W,
                reason='duchy 1806–1815')
    king(MEC, 'Frederick Francis I', '弗里德里希·弗朗茨一世', 1806, 1815, title='title.duke_gongjue',
         why='sovereign duke from the end of the Empire; grand duke from 1815', note_en='Duke from 1785; in exile during the French '
         'occupation (Dec 1806 – 1807, under a year); joined the Confederation of the Rhine (22 March 1808)',
         note_zh='1785年起为公爵；法国占领期间（1806年12月—1807年，不足一年）流亡；1808年3月22日加入莱茵邦联')

# ---- D8 Netherlands ------------------------------------------------------------------------------------------------------------
if NETHERLANDS != 'separate':
    merge_into(UKN, NL, 'the recognition of Belgian independence (Treaty of London, 1839) was a territorial loss of the same kingdom '
               'and house (§3.2)', '承认比利时独立（1839年伦敦条约）为同一王国与王室之领土损失（§3.2）', 'one kingdom across 1839 (§3.2)')
    join_rows(UKN, 'William I', 1815, 1839, 'one reign across 1839 (merged polities)')
    d.set_polity(UKN, name_en='Kingdom of the Netherlands', name_zh='荷兰王国', present_day_codes='NLD;BEL', source=W)
    phase_named(UKN, 1815, 'United Kingdom of the Netherlands', '尼德兰联合王国时期')
    phase_named(UKN, 1831, 'Belgian Revolt and Separation', '比利时独立与分离')
    if NETHERLANDS == 1813:
        span(UKN, start=1813)
        old, new = add_phase_at(UKN, 1815, 'United Kingdom of the Netherlands', '尼德兰联合王国时期',
                                'William I proclaimed king (16 March 1815)')
        d.set_phase(old, name_en='Sovereign Principality', name_zh='主权亲王国时期', source=W, reason='1813–1815')
        king(UKN, 'William I', '威廉一世', 1813, 1815, title='title.prince', why='Sovereign Prince (2 December 1813)',
             alt_name_en='William Frederick, Prince of Orange-Nassau', alt_name_zh='奥兰治-拿骚亲王威廉·弗雷德里克',
             note_en='Landed at Scheveningen (30 November 1813) and accepted the sovereignty as Sovereign Prince (2 December 1813)',
             note_zh='1813年11月30日于斯海弗宁恩登陆，12月2日接受主权为主权亲王')
        d.set_polity(UKN, founder_en='William I', founder_zh='威廉一世', source=W)

# ---- D9 United Kingdom ---------------------------------------------------------------------------------------------------------
if UK in ('merge', 'merge1707'):
    merge_into(UK1, UK2, 'the departure of the Irish Free State (6 December 1922) was a territorial loss of the same state; the name '
               'changed in 1927 (v1.7)', '爱尔兰自由邦之脱离（1922年12月6日）为同一国家之领土损失；国名于1927年变更（v1.7）', 'one state across 1922 (§3.2)')
    join_rows(UK1, 'George V', 1910, 1922, 'one reign across 1922 (merged polities)')
    join_rows(UK1, 'Andrew Bonar Law', 1922, 1922, 'one premiership across 1922 (merged polities)', second_name='Bonar Law')
    d.set_polity(UK1, name_en='United Kingdom of Great Britain and Northern Ireland', name_zh='大不列颠及北爱尔兰联合王国',
                 present_day_codes='GBR;IRL', source=W)
    phase_named(UK1, 1919, 'Postwar Strain and Irish Separation', '战后困境与爱尔兰分离')
if UK == 'merge1707':
    _gb_en, _gb_zh = strip_end(d.spans(GB)[0]['note_en'], d.spans(GB)[0]['note_zh'])
    span(GB, end=1801)
    d.merge(GB, UK1, source=W,
            reason_en='the Acts of Union 1800 added Ireland, which was not a polity of its own (executive appointed from London), to '
                      'the same state, with a new name and the Irish members sitting at Westminster: growth and renaming (§3.2, v1.7, v1.19)',
            reason_zh='1800年联合法令将并非独立政体（行政由伦敦任命）之爱尔兰并入同一国家，更改国名，爱尔兰议员进入威斯敏斯特：领土扩张与更名（§3.2，v1.7，v1.19）')
    d.join_spans(GB, source=W, reason='one state across 1801 (v1.19)')
    for r in d.t['retired_ids']:
        if r['replaced_by'] == UK1:
            d._note('set_retired', r['id'], f'replaced_by {UK1} -> {GB} ({UK1} itself merged into {GB})', W)
            r['replaced_by'] = GB; d._touch('retired_ids')
    join_rows(GB, 'George III', 1760, 1801, 'one reign across 1801 (merged polities)')
    join_rows(GB, 'William Pitt the Younger', 1783, 1801, 'one premiership across 1801 (merged polities)')
    d.set_polity(GB, name_en='United Kingdom of Great Britain and Northern Ireland', name_zh='大不列颠及北爱尔兰联合王国',
                 present_day_codes='GBR;IRL', source=W)

# ---- D11 Austria ---------------------------------------------------------------------------------------------------------------
if AUSTRIA == 'merge':
    merge_into(AUA, AUE, 'Francis II took the title Emperor of Austria for his hereditary lands (11 August 1804): a change of title by '
               'the same state and house (v1.7)', '弗朗茨二世为其世袭领地取“奥地利皇帝”称号（1804年8月11日）：同一国家与王室之称号变更（v1.7）',
               'one polity across 1804 (v1.7)')
    d.set_polity(AUA, name_en='Austrian Empire', name_zh='奥地利帝国', qualifier_en='', qualifier_zh='', source=W)
    d.rename_ruler(rid(AUA, 'Francis II', 1792), alt_name_en='Francis I', alt_name_zh='弗朗茨一世',
                   note_en='Emperor of Austria from 1804 as Francis I; Holy Roman Emperor 1792–1806', note_zh='1804年起为奥地利皇帝弗朗茨一世；1792—1806年为神圣罗马皇帝', source=W)
    d.rename_ruler(rid(AUA, 'Francis I', 1804), alt_name_en='Francis II', alt_name_zh='弗朗茨二世',
                   note_en='Archduke (as Francis II) 1792–1804; Holy Roman Emperor until 1806', note_zh='1792—1804年为大公（弗朗茨二世）；神圣罗马皇帝至1806年', source=W)

# ---- D12 North German Confederation ---------------------------------------------------------------------------------------------
if NGC in ('merge', 'separate'):
    for pid in (PRU, SAXp, MEC):
        span(pid, len(d.spans(pid)), end=1867)
        prune(pid, 'member state of the North German Confederation from 1867')
if NGC == 'merge':
    span(GER, start=1867)
    old, new = add_phase_at(GER, 1871, 'Unification and Bismarckian Consolidation', '统一与俾斯麦时期巩固',
                            'German Empire (constitution of 1 January 1871)')
    d.set_phase(old, name_en='North German Confederation', name_zh='北德意志邦联时期', source=W, reason='1867–1870')
    d.set_ruler(rid(GER, 'Wilhelm I', 1871), start=1867, source=W, reason='holder of the Bundespräsidium from 1 July 1867',
                note_en='King of Prussia; holder of the federal presidency (Bundespräsidium) of the North German Confederation from 1867; '
                        'German Emperor from 1 January 1871 (proclaimed 18 January)',
                note_zh='普鲁士国王；1867年起为北德意志邦联联邦主席（Bundespräsidium）；1871年1月1日起为德意志皇帝（1月18日宣告）')
    d.set_polity(GER, founder_en='Wilhelm I', founder_zh='威廉一世', present_day_codes='DEU;POL;FRA;RUS;LTU;DNK;CZE;BEL', source=W)
elif NGC == 'separate':
    rc = rating_copy(GER)
    ngc = d.add_polity(fields={'name_en': 'North German Confederation', 'name_zh': '北德意志邦联', 'region_id': 'reg.central_europe',
                               'present_day_codes': 'DEU;POL;RUS;LTU;DNK', 'evidence_tier': 'A', 'founder_en': 'Wilhelm I',
                               'founder_zh': '威廉一世'},
                       spans=[{'start': 1867, 'end': 1871, 'source': W}],
                       phases=[{'name_en': 'North German Confederation', 'name_zh': '北德意志邦联时期', 'start': 1867, 'end': 1871}],
                       ratings={**rc, 'method': 'manual', 'note_en': 'Copied from P01035; re-rate in Stage 3',
                                'note_zh': '暂录自P01035；第三阶段重评'},
                       source=W, reason_en='federal state under the constitution of 1 July 1867')
    king(ngc, 'Wilhelm I', '威廉一世', 1867, 1871, why='holder of the Bundespräsidium',
         note_en='King of Prussia; holder of the federal presidency (Bundespräsidium)', note_zh='普鲁士国王；联邦主席（Bundespräsidium）')
    NEW['ngc'] = ngc

# ---- D13 Duchy of Warsaw -------------------------------------------------------------------------------------------------------
if WARSAW_END != 1815:
    span(WAR, end=WARSAW_END)
    prune(WAR, 'Russian occupation from February 1813')

# ---- D14 Swiss Confederation 1803–1848 -------------------------------------------------------------------------------------------
if SWISS_1803:
    rc = rating_copy(HEL)
    sw = d.add_polity(fields={'name_en': 'Swiss Confederation', 'name_zh': '瑞士邦联', 'qualifier_en': '1803–1848', 'qualifier_zh': '1803—1848年',
                              'region_id': 'reg.central_europe', 'present_day_codes': 'CHE', 'evidence_tier': 'A'},
                      spans=[{'start': 1803, 'end': 1848, 'source': W}],
                      phases=[{'name_en': 'Act of Mediation', 'name_zh': '调停法时期', 'start': 1803, 'end': 1813},
                              {'name_en': 'Restoration and Regeneration', 'name_zh': '复辟与更新时期', 'start': 1814, 'end': 1848}],
                      ratings={**rc, 'method': 'manual', 'note_en': 'Copied from P00910; re-rate in Stage 3', 'note_zh': '暂录自P00910；第三阶段重评'},
                      source=W, reason_en='a confederation with a standing diet acting for the cantons (I5 v1.12); missing from the data')
    NEW['swiss'] = sw
    for y, en, zh, canton_en, canton_zh, alt in (
            (1803, "Louis d'Affry", '路易·达弗里', 'Fribourg', '弗里堡', ''), (1804, 'Niklaus Rudolf von Wattenwyl', '尼克劳斯·鲁道夫·冯·瓦滕维尔', 'Bern', '伯尔尼', ''),
            (1805, 'Peter Glutz-Ruchti', '彼得·格卢茨-鲁赫蒂', 'Solothurn', '索洛图恩', ''), (1806, 'Andreas Merian', '安德烈亚斯·梅里安', 'Basel', '巴塞尔', ''),
            (1807, 'Hans von Reinhard', '汉斯·冯·赖因哈德', 'Zürich', '苏黎世', ''), (1808, 'Vinzenz Rüttimann', '文岑茨·吕蒂曼', 'Lucerne', '卢塞恩', ''),
            (1809, "Louis d'Affry", '路易·达弗里', 'Fribourg', '弗里堡', ''), (1810, 'Niklaus Rudolf von Wattenwyl', '尼克劳斯·鲁道夫·冯·瓦滕维尔', 'Bern', '伯尔尼', ''),
            (1811, 'Heinrich Grimm von Wartenfels', '海因里希·格里姆·冯·瓦滕费尔斯', 'Solothurn', '索洛图恩', ''),
            (1812, 'Peter Burckhardt', '彼得·布克哈特', 'Basel', '巴塞尔', ''), (1813, 'Hans von Reinhard', '汉斯·冯·赖因哈德', 'Zürich', '苏黎世', '')):
        king(sw, en, zh, y, y, role='head_of_state', title='title.landammann', why='Landammann der Schweiz (annual, Act of Mediation)',
             note_en=f'Chief magistrate of the directorial canton ({canton_en})', note_zh=f'主持州（{canton_zh}）首席行政长官')

# ---- D16 Second World War occupations --------------------------------------------------------------------------------------------
WW2 = {}
if WW2_GAPS in ('luxembourg', 'all'):
    WW2[LUX] = (1940, 1944)
if WW2_GAPS == 'all':
    WW2.update({NLp: (1940, 1945), BEL: (1940, 1944), NOR: (1940, 1945)})
for pid, (a, b) in WW2.items():
    if pid == LUX:
        for p in d.phases(LUX):
            if p['start'] == '1867':
                d.set_phase(p['phase_id'], end=1940, source=W, reason='phase boundary at the German invasion (1940)')
            if p['start'] == '1945':
                d.set_phase(p['phase_id'], start=1941, source=W, reason='phase boundary at the German invasion (1940)')
    gap_rulers(pid, a, b, 'German occupation; the government in exile')
    d.add_gap(pid, last_year=a, resume_year=b, source=W, reason_en='German occupation; the sovereign and government in exile')

# ---- D15 personal unions ---------------------------------------------------------------------------------------------------------
live = alive()
if UNIONS:
    d.add_union('Sweden and Norway', '瑞典—挪威联合', [(SWE, 1814, 1905), (NOR, 1814, 1905)], source=W,
                note_en='After the Treaty of Kiel and the brief Swedish–Norwegian War, the Storting elected Charles XIII king (4 November '
                        '1814); Norway kept its own constitution, parliament, government and army, sharing the king and foreign policy. '
                        'Dissolved by the Storting (7 June 1905) and the Karlstad agreement.',
                note_zh='基尔条约与短暂之瑞挪战争后，挪威议会选卡尔十三世为王（1814年11月4日）；挪威保有本国宪法、议会、政府与军队，与瑞典共戴一君并共掌外交。'
                        '1905年6月7日挪威议会宣布解除联合，经卡尔斯塔德协议确认。')
    nl_members = [(NLp, 1815, 1890)] if NETHERLANDS != 'separate' else [(UKN, 1815, 1839), (NL, 1839, 1890)]
    d.add_union('Netherlands and Luxembourg', '荷兰—卢森堡联合', nl_members + [(LUX, 1815, 1890)], source=W,
                note_en='The Congress of Vienna made Luxembourg a grand duchy for William I of the Netherlands, a member of the German '
                        'Confederation; his successors William II and William III held both. Ended when Wilhelmina succeeded in the '
                        'Netherlands and Adolphe of Nassau-Weilburg in Luxembourg under the Nassau Family Pact (1890).',
                note_zh='维也纳会议立卢森堡为大公国，授荷兰国王威廉一世，为德意志邦联成员；其继承者威廉二世、威廉三世兼领两国。1890年威廉明娜继荷兰王位，'
                        '拿骚-魏尔堡的阿道夫依拿骚家族协定继卢森堡大公位，联合遂告终。')
    d.add_union('Saxony and Warsaw', '萨克森—华沙联合', [(SAXp, 1807, 1813), (WAR, 1807, min(WARSAW_END, 1815))], source=W,
                note_en='By the Treaties of Tilsit Napoleon gave the new Duchy of Warsaw to Frederick Augustus I of Saxony as duke (1807); '
                        'it had its own constitution, Sejm and army. Ended when Russia occupied the duchy (1813).',
                note_zh='依提尔西特条约，拿破仑将新设之华沙公国授予萨克森国王腓特烈·奥古斯特一世为公爵（1807年）；公国有本国宪法、议会与军队。1813年俄国占领公国，联合遂告终。')

# ---- D17 relations ---------------------------------------------------------------------------------------------------------------
live = alive()
if RELATIONS:
    def rel(a, b, t, s='', en='', zh='', e=''):
        if a in live and b in live:
            d.add_relation(a, b, t, start=s, end=e, source=W, note_en=en, note_zh=zh)
    rel(EMP1, RES, 'succeeded_by', 1814 if FRANCE_1814 else 1815, 'First abdication of Napoleon (6 April 1814)', '拿破仑首次退位（1814年4月6日）')
    rel(RES, JUL, 'succeeded_by', 1830, 'July Revolution', '七月革命')
    rel(JUL, FR2, 'succeeded_by', 1848, 'February Revolution', '二月革命')
    rel(FR2, EMP2, 'succeeded_by', 1852, 'Coup of 2 December 1851; empire proclaimed 2 December 1852', '1851年12月2日政变；1852年12月2日称帝')
    rel(EMP2, FR3, 'succeeded_by', 1870, 'Sedan; republic proclaimed 4 September 1870', '色当战役；1870年9月4日宣布共和')
    rel(HOL, EMP1, 'merged_into', 1810, 'Annexed by France (9 July 1810)', '并入法国（1810年7月9日）')
    rel(BEL, UKN, 'split_from', 1830, 'Belgian Revolution', '比利时革命')
    rel(NOR, DKO, 'split_from', 1814, 'Treaty of Kiel; Norwegian Constitution of 17 May 1814', '基尔条约；1814年5月17日挪威宪法')
    rel(IFS, UKp, 'split_from', 1922, 'Anglo-Irish Treaty', '英爱条约')
    rel(VAL, HEL, 'split_from', 1802, 'Separated by Napoleon (Rhodanic Republic)', '拿破仑使之分立（罗讷共和国）')
    rel(VAL, EMP1, 'merged_into', 1810, 'Annexed as the department of Simplon', '并为法国辛普朗省')
    rel(AUEp, AH, 'succeeded_by', 1867, 'Austro-Hungarian Compromise', '奥匈折衷方案')
    for p in (HKS, HANp, NAS):
        rel(p, PRU, 'merged_into', 1866, 'Annexed by Prussia after the Austro-Prussian War', '普奥战争后并入普鲁士')
    if NGC in ('merge', 'separate'):
        tgt = GER if NGC == 'merge' else NEW['ngc']
        for p in (PRU, SAXp, MEC):
            rel(p, tgt, 'merged_into', 1867, 'Member state of the North German Confederation (constitution of 1 July 1867)',
                '北德意志邦联成员邦（1867年7月1日宪法）')
        if NGC == 'separate':
            rel(NEW['ngc'], GER, 'succeeded_by', 1871, 'Renamed German Empire on the accession of the southern states', '南德诸邦加入后改称德意志帝国')
        south = (BAVp, WUR, BAD, HDA)
    else:
        south = (PRU, SAXp, MEC, BAVp, WUR, BAD, HDA)
    for p in south:
        rel(p, GER, 'merged_into', 1871, 'Member state of the German Empire', '德意志帝国成员邦')
    rel(GER, WEI, 'succeeded_by', 1918, 'November Revolution', '十一月革命')
    if 'swiss' in NEW:
        rel(HEL, NEW['swiss'], 'succeeded_by', 1803, 'Act of Mediation', '调停法')
        rel(NEW['swiss'], CH, 'succeeded_by', 1848, 'Federal Constitution of 12 September 1848', '1848年9月12日联邦宪法')
    if DENMARK == 'separate':
        rel(DKO, DK, 'succeeded_by', 1814)
    if NETHERLANDS == 'separate':
        rel(UKN, NL, 'succeeded_by', 1839)
    if UK == 'separate':
        rel(UK1, UK2, 'succeeded_by', 1922)
    if ELECTORS == 'separate':
        rel(BAV, KBV, 'succeeded_by', 1806)
    if HANOVER == 'separate':
        d.add_relation(KHA, BRL, 'restoration_of', source=W, note_en='Electorate restored 1813, kingdom 1814 (new title)',
                       note_zh='1813年选侯国复国，1814年称王（新称号）')

# ---- D1 notes, names, codes ---------------------------------------------------------------------------------------------------------


GAPS = {   # (polity, resume year): (cause en, cause zh, rest en, rest zh)
    (SAXp, 1815): ('the king a prisoner after Leipzig (October 1813); Russian (Repnin), then Prussian government-general',
                   '莱比锡战役（1813年10月）后国王被俘；先后由俄国（列普宁）与普鲁士设总督府统治',
                   'the Congress of Vienna returned Frederick Augustus I (June 1815) with two-fifths of the kingdom; the rest went to Prussia '
                   '(§3.3: the same king, house and title, two years).',
                   '维也纳会议使腓特烈·奥古斯特一世复位（1815年6月），保有王国五分之二，余地归普鲁士（§3.3：同一国王、王室与称号，相隔两年）。'),
    (HKS, 1813): ('French occupation (1 November 1806) and annexation to the Kingdom of Westphalia (1807); the elector in exile',
                  '法国占领（1806年11月1日）并并入威斯特伐利亚王国（1807年）；选帝侯流亡',
                  'William I re-entered Kassel (21 November 1813) after Leipzig (§3.3: the same elector and title, seven years). He kept '
                  'the electoral title after the Empire had ended; the only electorate in the German Confederation.',
                  '莱比锡战役后威廉一世重返卡塞尔（1813年11月21日）（§3.3：同一选帝侯与称号，相隔七年）。帝国解体后仍保留选帝侯称号，为德意志邦联中唯一之选侯国。'),
    (HANp, 1813): ('French occupation (Convention of Artlenburg, 1803), Prussian occupation (1806), division between the Kingdom of '
                   'Westphalia and France (1807–1813)', '法国占领（1803年阿尔滕堡协定）、普鲁士占领（1806年）、分属威斯特伐利亚王国与法国（1807—1813年）',
                   'the electorate was restored under George III after Leipzig (November 1813; §3.3: the same house and title, 10 years) '
                   'and raised to the Kingdom of Hanover at the Congress of Vienna (12 October 1814; v1.7). Personal union with Britain '
                   'until 1837, when Salic law gave the crown to Ernest Augustus.',
                   '莱比锡战役后选侯国于乔治三世治下复国（1813年11月；§3.3：同一王室与称号，相隔10年），于维也纳会议升为汉诺威王国（1814年10月12日；v1.7）。'
                   '与英国共主邦联至1837年，其后依萨利克法由恩斯特·奥古斯特继位。'),
    (LUX, 1944): ('German occupation (10 May 1940), de facto annexation (1942); Grand Duchess Charlotte and the government in exile '
                  'in London without territory (S47 convention)', '德国占领（1940年5月10日），1942年事实吞并；夏洛特女大公与政府流亡伦敦，无领土（S47惯例）',
                  'Luxembourg was liberated (September 1944) and its government returned (§3.3: the same sovereign and constitution, '
                  'four years); Charlotte returned in April 1945.', '卢森堡获解放（1944年9月），政府回国（§3.3：同一君主与宪法，相隔四年）；夏洛特于1945年4月回国。'),
    (UKN, 1945): ('German occupation (May 1940); Queen Wilhelmina and the government in exile in London', '德国占领（1940年5月）；威廉明娜女王与政府流亡伦敦',
                  'the government returned on liberation (1945; §3.3).', '解放后政府回国（1945年；§3.3）。'),
    (NL, 1945): ('German occupation (May 1940); Queen Wilhelmina and the government in exile in London', '德国占领（1940年5月）；威廉明娜女王与政府流亡伦敦',
                 'the government returned on liberation (1945; §3.3).', '解放后政府回国（1945年；§3.3）。'),
    (BEL, 1944): ('German occupation (May 1940); the government in exile in London, the king a prisoner', '德国占领（1940年5月）；政府流亡伦敦，国王被囚',
                  'the government returned on liberation (September 1944; §3.3).', '解放后政府回国（1944年9月；§3.3）。'),
    (NOR, 1945): ('German occupation (1940); King Haakon VII and the government in exile in London', '德国占领（1940年）；哈康七世与政府流亡伦敦',
                  'the king and government returned (1945; §3.3).', '国王与政府回国（1945年；§3.3）。'),
}

NOTE = {}
NOTE[EMP1] = ('The Senate proclaimed First Consul Napoleon Bonaparte Emperor of the French (18 May 1804; R1). The Empire annexed the '
              'Low Countries, the Rhineland, north-western Italy and Illyria; the Napoleonic client states are reviewed under I2 at 2.14.',
              '元老院宣布第一执政拿破仑·波拿巴为法国人的皇帝（1804年5月18日；R1）。帝国吞并低地国家、莱茵兰、意大利西北部与伊利里亚；拿破仑附庸国于2.14依I2复核。',
              ('Ends 1814: after the Allies took Paris Napoleon abdicated (6 April 1814) and Louis XVIII was restored. His return in the Hundred '
               'Days (20 March – 22 June 1815) lasted under a year and is not a span (§3.3a).') if FRANCE_1814 else
              'Ends 1815: Napoleon abdicated after Waterloo (22 June 1815).',
              '1814年终：联军攻占巴黎后拿破仑退位（1814年4月6日），路易十八复辟。百日王朝（1815年3月20日—6月22日）不足一年，不另立时段（§3.3a）。' if FRANCE_1814 else
              '1815年终：滑铁卢战役后拿破仑退位（1815年6月22日）。')
NOTE[HOL] = ('Napoleon turned the Batavian Republic into a kingdom for his brother Louis (5 June 1806). A French client state: its '
             'inclusion under I2 is reviewed at 2.14 with the other Napoleonic states.',
             '拿破仑将巴达维亚共和国改为王国，以其弟路易为王（1806年6月5日）。为法国附庸国：其是否符合I2，于2.14与其他拿破仑附庸国一并复核。',
             'Ends 1810: Louis abdicated (1 July 1810) and Napoleon annexed the kingdom to France (9 July).',
             '1810年终：路易退位（1810年7月1日），拿破仑将王国并入法国（7月9日）。')
NOTE[MON] = ('The Grimaldi principality, annexed by France in 1793, was restored to Honoré IV by the Treaty of Paris (30 May 1814). '
             'Nominal start: 1297 (Grimaldi seizure of Monaco; protectorate of Spain 1524–1641 and France 1641–1793, I2). A protectorate '
             'of the Kingdom of Sardinia, which garrisoned it (1815–1860); Menton and Roquebrune were lost (1848) and sold to France by '
             'the Franco-Monegasque Treaty (1861), which recognised its sovereignty. Under French protection (1918 treaty). The '
             'Sardinian protectorate is reviewed under I2 at 2.14.',
             '1793年为法国吞并之格里马尔迪亲王国，依巴黎条约（1814年5月30日）归还奥诺雷四世。名义起始：1297年（格里马尔迪家族夺取摩纳哥；1524—1641年为西班牙、'
             '1641—1793年为法国保护国，I2）。1815—1860年为撒丁王国保护国并由其驻军；芒通与罗克布吕讷于1848年脱离，依1861年法摩条约售予法国，该条约承认其主权。'
             '受法国保护（1918年条约）。撒丁保护期于2.14依I2复核。', '', '')
NOTE[RES] = (('Louis XVIII returned after Napoleon\'s abdication (April 1814) and granted the Charter (4 June 1814), a new constitutional '
              'order (R1; §3.4). He spent the Hundred Days at Ghent (March–July 1815, under a year, §3.3a).') if FRANCE_1814 else
             'Louis XVIII returned after Waterloo (July 1815) under the Charter of 1814, a new constitutional order (R1; §3.4).',
             ('拿破仑退位后路易十八归国（1814年4月），颁布宪章（1814年6月4日），为新宪政秩序（R1；§3.4）。百日王朝期间流亡根特（1815年3月—7月，不足一年，§3.3a）。')
             if FRANCE_1814 else '滑铁卢战役后路易十八依1814年宪章归国（1815年7月），为新宪政秩序（R1；§3.4）。',
             'Ends 1830: the July Revolution deposed Charles X.', '1830年终：七月革命推翻查理十世。')
NOTE[JUL] = ('The July Revolution (27–29 July 1830) brought Louis Philippe of Orléans to the throne as King of the French under a revised '
             'Charter (9 August 1830): a new regime and constitutional order (R1).',
             '七月革命（1830年7月27—29日）使奥尔良的路易-菲利普依修订之宪章登位为法国人的国王（1830年8月9日）：新政权与宪政秩序（R1）。',
             'Ends 1848: the February Revolution forced Louis Philippe to abdicate.', '1848年终：二月革命迫使路易-菲利普退位。')
NOTE[FR2] = ('The provisional government proclaimed the republic during the February Revolution (24–25 February 1848); constitution '
             'of 4 November 1848. Louis-Napoléon Bonaparte was elected president (December 1848) and seized power in the coup of '
             '2 December 1851.', '二月革命中临时政府宣布成立共和国（1848年2月24—25日）；1848年11月4日宪法。路易-拿破仑·波拿巴当选总统（1848年12月），'
             '于1851年12月2日政变中夺权。',
             'Ends 1852: a plebiscite approved the restoration of the empire, proclaimed on 2 December 1852 (R1).',
             '1852年终：公民投票批准恢复帝制，1852年12月2日宣布成立帝国（R1）。')
NOTE[EMP2] = ('Napoleon III proclaimed the Second Empire (2 December 1852), an authoritarian empire that liberalised from 1860 '
              '(Liberal Empire, constitution of 1870).', '拿破仑三世宣布成立第二帝国（1852年12月2日），为威权帝制，1860年起渐趋自由化（自由帝国，1870年宪法）。',
              'Ends 1870: Napoleon III was captured at Sedan and the republic was proclaimed in Paris (4 September 1870).',
              '1870年终：拿破仑三世于色当被俘，巴黎宣布成立共和国（1870年9月4日）。')
NOTE[FR3] = ('The Government of National Defence proclaimed the republic at the Hôtel de Ville (4 September 1870); constitutional laws '
             'of 1875. Paris Commune (1871) suppressed.', '国防政府于巴黎市政厅宣布成立共和国（1870年9月4日）；1875年宪法性法律。1871年巴黎公社被镇压。',
             'Ends 1940: after the defeat of 1940 the National Assembly gave Pétain full powers (10 July 1940) and the French State '
             'replaced the republic.', '1940年终：1940年战败后国民议会授贝当全权（1940年7月10日），法兰西国取代共和国。')
_nl = ('After the liberation from France a provisional government took power (November 1813), and William Frederick of '
       'Orange-Nassau landed (30 November) and accepted the sovereignty as Sovereign Prince (2 December 1813); constitution of 1814. '
       'He proclaimed himself king (16 March 1815), and the Congress of Vienna joined the Southern Netherlands to the kingdom. '
       if NETHERLANDS == 1813 else
       'William I proclaimed himself king (16 March 1815), and the Congress of Vienna joined the Southern Netherlands to the former '
       'Sovereign Principality (1813–1815). ')
_nlz = ('脱离法国后临时政府掌权（1813年11月），奥兰治-拿骚的威廉·弗雷德里克登陆（11月30日）并接受主权为主权亲王（1813年12月2日）；1814年宪法。'
        '1815年3月16日自立为王，维也纳会议将南尼德兰并入王国。' if NETHERLANDS == 1813 else
        '威廉一世自立为王（1815年3月16日），维也纳会议将南尼德兰并入原主权亲王国（1813—1815年）。')
if NETHERLANDS != 'separate':
    NOTE[UKN] = (_nl + 'The south revolted (1830) and Belgium became independent, recognised by the Treaty of London (1839): a '
                 'territorial loss of the same kingdom (§3.2). Constitutional revision of 1848 (parliamentary monarchy; v1.4).',
                 _nlz + '南部起义（1830年），比利时独立，经伦敦条约（1839年）承认：为同一王国之领土损失（§3.2）。1848年修宪（议会君主制；v1.4）。', '', '')
else:
    NOTE[UKN] = (_nl, _nlz, 'Ends 1839: William I accepted the Treaty of London recognising Belgium.', '1839年终：威廉一世接受承认比利时之伦敦条约。')
    NOTE[NL] = ('The kingdom after William I accepted Belgian independence (Treaty of London, 19 April 1839); constitutional revision of 1848.',
                '威廉一世接受比利时独立（1839年4月19日伦敦条约）后之王国；1848年修宪。', '', '')
NOTE[LUX] = ('The Congress of Vienna made Luxembourg a grand duchy for William I of the Netherlands (9 June 1815), a member of the German '
             'Confederation with a Prussian federal garrison; personal union with the Netherlands (1815–1890). Most of the country joined '
             'the Belgian Revolution (1830–1839) and its western part went to Belgium (1839). The Treaty of London (1867) made it neutral and '
             'removed the garrison; Adolphe of Nassau-Weilburg succeeded in 1890. Occupied by Germany in the First World War with its '
             'government in place (not a gap).',
             '维也纳会议立卢森堡为大公国，授荷兰国王威廉一世（1815年6月9日），为德意志邦联成员，设普鲁士联邦驻军；与荷兰共主邦联（1815—1890年）。大部分国土参与比利时革命'
             '（1830—1839年），西部于1839年归比利时。1867年伦敦条约使其中立并撤除驻军；1890年拿骚-魏尔堡的阿道夫继位。第一次世界大战中为德国占领，政府仍在（不作中断）。', '', '')
NOTE[BEL] = ('The southern provinces revolted against William I; the provisional government declared independence (4 October 1830), '
             'the National Congress adopted the constitution (1831) and elected Leopold of Saxe-Coburg king. Independence recognised by the '
             'Treaty of London (1839). In both world wars most of the country was occupied, but the state kept territory and a government: '
             'the Yser front (1914–1918) and the Belgian Congo under the government in London (1940–1944). Federal state from 1993.',
             '南部诸省反抗威廉一世；临时政府宣布独立（1830年10月4日），国民议会通过宪法（1831年）并选萨克森-科堡的利奥波德为王。伦敦条约（1839年）承认其独立。'
             '两次世界大战中大部分国土被占，但国家保有领土与政府：伊瑟河前线（1914—1918年）与伦敦流亡政府治下之比属刚果（1940—1944年）。1993年起为联邦制国家。', '', '')
_uk = ('The Acts of Union 1800 united the Kingdom of Great Britain and the Kingdom of Ireland (1 January 1801; R1). From 1801 to 1837 its '
       'kings were also rulers of Hanover (personal union).')
_ukz = '1800年联合法令将大不列颠王国与爱尔兰王国合为一国（1801年1月1日；R1）。1801—1837年其国王兼领汉诺威（共主邦联）。'
if UK == 'merge1707':
    NOTE[GB] = (_gb_en + ' The Acts of Union 1800 added the Kingdom of Ireland, which was not a polity of its own (its executive was appointed from '
                'London), and renamed the state the United Kingdom of Great Britain and Ireland (1 January 1801); the Irish members joined the '
                'Parliament at Westminster: growth and renaming of the same state (§3.2, v1.7, v1.19). The Irish Free State left under the '
                'Anglo-Irish Treaty (6 December 1922), a territorial loss; the name became United Kingdom of Great Britain and Northern '
                'Ireland (Royal and Parliamentary Titles Act 1927).',
                _gb_zh + '1800年联合法令并入并非独立政体（其行政由伦敦任命）之爱尔兰王国，国名改为大不列颠及爱尔兰联合王国（1801年1月1日），爱尔兰议员进入威斯敏斯特议会：'
                '同一国家之扩张与更名（§3.2，v1.7，v1.19）。依英爱条约爱尔兰自由邦脱离（1922年12月6日），为领土损失；国名改为大不列颠及北爱尔兰联合王国（1927年王室及议会称号法）。', '', '')
elif UK == 'merge':
    NOTE[UK1] = (_uk + ' The Irish Free State left the United Kingdom under the Anglo-Irish Treaty (6 December 1922), a territorial loss '
                 '(§3.2); the name became United Kingdom of Great Britain and Northern Ireland (Royal and Parliamentary Titles Act 1927).',
                 _ukz + '依英爱条约爱尔兰自由邦脱离联合王国（1922年12月6日），为领土损失（§3.2）；国名改为大不列颠及北爱尔兰联合王国（1927年王室及议会称号法）。', '', '')
else:
    NOTE[UK1] = (_uk, _ukz, 'Ends 1922: the Irish Free State left the United Kingdom (6 December 1922).', '1922年终：爱尔兰自由邦脱离联合王国（1922年12月6日）。')
    NOTE[UK2] = ('The United Kingdom after the departure of the Irish Free State (6 December 1922); renamed in 1927.', '爱尔兰自由邦脱离后之联合王国（1922年12月6日）；1927年更名。', '', '')
_dk_en, _dk_zh = strip_end(next(s for s in d.spans(DKO))['note_en'], next(s for s in d.spans(DKO))['note_zh'])
if DENMARK == 'merge':
    NOTE[DKO] = (_dk_en + ' By the Treaty of Kiel (1814) Denmark ceded Norway to Sweden, a territorial loss of the same kingdom and house '
                 '(§3.2). Constitution of 5 June 1849 (constitutional monarchy, v1.4); Schleswig and Holstein were lost in 1864. Under '
                 'German occupation (1940–1945) the king and the Danish administration stayed (not a gap).',
                 _dk_zh + '依基尔条约（1814年）丹麦将挪威割让瑞典，为同一王国与王室之领土损失（§3.2）。1849年6月5日宪法（君主立宪，v1.4）；1864年丧失石勒苏益格与荷尔斯泰因。'
                 '德国占领期间（1940—1945年）国王与丹麦行政机构仍在（不作中断）。', '', '')
else:
    NOTE[DK] = ('The kingdom after the Treaty of Kiel (1814); constitution of 1849.', '基尔条约（1814年）后之王国；1849年宪法。', '', '')
NOTE[NOR] = ('Denmark ceded Norway to Sweden at Kiel (14 January 1814); the Norwegians declared independence, adopted the Eidsvoll '
             'constitution (17 May 1814) and elected Christian Frederick king. After a short war with Sweden (Convention of Moss) the '
             'Storting elected Charles XIII (4 November 1814): personal union with Sweden until 1905 (v1.15). King Haakon VII from 1905. '
             'Under German occupation (1940–1945) the king and government in London kept the merchant fleet and overseas territory (not a '
             'gap).', '丹麦于基尔将挪威割让瑞典（1814年1月14日）；挪威人宣布独立，通过埃兹沃尔宪法（1814年5月17日）并选克里斯蒂安·弗雷德里克为王。经与瑞典短暂交战（莫斯协定），'
             '挪威议会选卡尔十三世为王（1814年11月4日）：与瑞典共主邦联至1905年（v1.15）。1905年起哈康七世为王。德国占领期间（1940—1945年）伦敦之国王与政府保有商船队与海外领土（不作中断）。', '', '')
NOTE[VAL] = ('Napoleon separated the Valais from the Helvetic Republic as the independent Rhodanic Republic (August 1802) to secure the '
             'Simplon road; a French client state, reviewed under I2 at 2.14.', '拿破仑为控制辛普朗山道，使瓦莱脱离海尔维第共和国，立为独立之罗讷共和国（1802年8月）；为法国附庸国，于2.14依I2复核。',
             'Ends 1810: annexed to France as the department of Simplon (12 November 1810); it joined the Swiss Confederation as a canton in 1815.',
             '1810年终：并入法国为辛普朗省（1810年11月12日）；1815年作为州加入瑞士邦联。')
NOTE[HKS] = ('Landgrave William IX of Hesse-Kassel was raised to elector by the Imperial Recess (1803); the entry starts with it (HRE '
             'significance filter). Nominal start: 1567 (Landgraviate of Hesse-Kassel formed in the partition of Hesse; HRE significance filter).',
             '黑森-卡塞尔方伯威廉九世依帝国代表重要决议（1803年）升为选帝侯；本条目自此起算（神圣罗马帝国重要性筛选）。名义起始：1567年（黑森分治而成黑森-卡塞尔方伯国；神圣罗马帝国重要性筛选）。',
             'Ends 1866: the elector sided with Austria and Prussia annexed the electorate after the Austro-Prussian War.',
             '1866年终：选帝侯附奥地利，普奥战争后选侯国为普鲁士吞并。')
NOTE[AUE] = ('Francis II proclaimed the Empire of Austria for the hereditary lands of the Habsburg Monarchy (11 August 1804) and laid down '
             'the Holy Roman crown (1806). Hungary kept its own constitution until 1849 (personal union, S50). Whether an elevation to '
             'emperor starts a new polity (R1) or is a change of title (v1.7) is decided together with Russia 1721 and the Korean Empire '
             '1897.' if AUSTRIA == 'separate' else '',
             '弗朗茨二世为哈布斯堡君主国之世袭领地宣布成立奥地利帝国（1804年8月11日），并于1806年放弃神圣罗马帝国皇冠。匈牙利保有本国宪法至1849年（共主邦联，S50）。'
             '升格为帝国是否开启新政体（R1）或仅为称号变更（v1.7），与俄国1721年及大韩帝国1897年一并裁定。' if AUSTRIA == 'separate' else '',
             'Ends 1867: the Austro-Hungarian Compromise created the dual monarchy (R1).', '1867年终：奥匈折衷方案建立二元君主国（R1）。')
if AUSTRIA == 'merge':
    _au_en, _au_zh = strip_end(d.spans(AUA)[0]['note_en'], d.spans(AUA)[0]['note_zh'])
    NOTE[AUA] = (_au_en + ' Francis II proclaimed the Empire of Austria for his hereditary lands (11 August 1804); the patent left the realms\' '
                 'constitutions and rights unchanged, so this is a change of title by the same state and house (v1.7, v1.19). He laid down '
                 'the Holy Roman crown in 1806. Hungary kept its own constitution until 1849 (personal union, S50).',
                 _au_zh + '弗朗茨二世为其世袭领地宣布成立奥地利帝国（1804年8月11日）；诏书保留各领地之宪制与权利不变，故为同一国家与王室之称号变更（v1.7，v1.19）。'
                 '1806年放弃神圣罗马帝国皇冠。匈牙利保有本国宪法至1849年（共主邦联，S50）。',
                 'Ends 1867: the Austro-Hungarian Compromise created the dual monarchy (R1).', '1867年终：奥匈折衷方案建立二元君主国（R1）。')
    del NOTE[AUE]
NOTE[NAS] = ('Formed by the union of Nassau-Usingen and Nassau-Weilburg as a sovereign duchy when both joined the Confederation of the '
             'Rhine (July–August 1806).', '拿骚-乌辛根与拿骚-魏尔堡加入莱茵邦联时合并为主权公国（1806年7—8月）。',
             'Ends 1866: Duke Adolphe sided with Austria and Prussia annexed the duchy; he became Grand Duke of Luxembourg in 1890.',
             '1866年终：阿道夫公爵附奥地利，公国为普鲁士吞并；1890年其成为卢森堡大公。')
NOTE[BAD] = (('Margrave Charles Frederick, who had reunited Baden (1771), was raised to elector by the Imperial Recess (1803); the entry '
              'starts with it (HRE significance filter, as Hesse). Nominal start: 1112 (Hermann II first styled Margrave of Baden; HRE '
              'significance filter). Grand duchy on joining the Confederation of the Rhine (1806; v1.7); constitution of 1818.')
             if FILTER_STARTS else
             'Elector Charles Frederick became grand duke on joining the Confederation of the Rhine (1806); constitution of 1818.',
             ('1771年重新统一巴登之边疆伯爵卡尔·弗里德里希依帝国代表重要决议（1803年）升为选帝侯；本条目自此起算（神圣罗马帝国重要性筛选，同黑森）。名义起始：1112年'
              '（赫尔曼二世始称巴登边疆伯爵；神圣罗马帝国重要性筛选）。1806年加入莱茵邦联后为大公国（v1.7）；1818年宪法。') if FILTER_STARTS else
             '选帝侯卡尔·弗里德里希加入莱茵邦联后为大公（1806年）；1818年宪法。',
             'Ends 1871: Baden became a member state of the German Empire.', '1871年终：巴登成为德意志帝国成员邦。')
NOTE[HDA] = ('Landgrave Louis X of Hesse-Darmstadt became sovereign grand duke (Louis I) on joining the Confederation of the Rhine '
             '(August 1806). Nominal start: 1567 (Landgraviate of Hesse-Darmstadt formed in the partition of Hesse; HRE significance '
             'filter). Constitution of 1820. Its province of Upper Hesse belonged to the North German Confederation (1867–1870); the '
             'state itself joined the Empire in 1871.',
             '黑森-达姆施塔特方伯路德维希十世加入莱茵邦联后成为主权大公（路德维希一世，1806年8月）。名义起始：1567年（黑森分治而成黑森-达姆施塔特方伯国；神圣罗马帝国重要性筛选）。'
             '1820年宪法。其上黑森省属北德意志邦联（1867—1870年）；本邦于1871年加入帝国。',
             'Ends 1871: Hesse became a member state of the German Empire.', '1871年终：黑森成为德意志帝国成员邦。')
_bav_end = (('Ends 1871: Bavaria became a member state of the German Empire (with reserved rights); it remained a kingdom until 1918.',
             '1871年终：巴伐利亚成为德意志帝国成员邦（保有特别权利）；作为王国延续至1918年。'))
if ELECTORS == 'merge':
    s1 = d.spans(BAV)[0]
    NOTE[BAV] = (s1['note_en'], s1['note_zh'], *_bav_end)
    GAPS[(BAV, 1714)] = ('Austrian occupation after Blenheim (Treaty of Ilbersheim, 1704); the elector in exile in the Netherlands and under '
                         'the imperial ban (1706)', '布伦海姆战役后奥地利占领（1704年伊尔贝斯海姆条约）；选帝侯流亡尼德兰并遭帝国禁令（1706年）',
                         'the Treaty of Baden (1714) restored Max Emanuel (§3.3: the same house and title, 10 years). Maximilian IV Joseph took '
                         'the title King of Bavaria (1 January 1806), with sovereignty in the Confederation of the Rhine: a change of title by '
                         'the same state and house (v1.7), as Prussia 1701. Constitution of 1818.',
                         '巴登条约（1714年）使马克西米利安·埃马努埃尔复位（§3.3：同一王室与称号，相隔10年）。马克西米利安四世·约瑟夫称巴伐利亚国王（1806年1月1日），'
                         '于莱茵邦联中获主权：同一国家与王室之称号变更（v1.7），同普鲁士1701年。1818年宪法。')
else:
    NOTE[KBV] = ('Elector Maximilian IV Joseph took the title King of Bavaria (1 January 1806); constitution of 1818.',
                 '选帝侯马克西米利安四世·约瑟夫称巴伐利亚国王（1806年1月1日）；1818年宪法。', *_bav_end)
_sax_end = ('Ends 1867: Saxony became a member state of the North German Confederation (constitution of 1 July 1867), later of the German '
            'Empire; it remained a kingdom until 1918.' if NGC in ('merge', 'separate') else
            'Ends 1871: Saxony became a member state of the German Empire; it remained a kingdom until 1918.',
            '1867年终：萨克森成为北德意志邦联成员邦（1867年7月1日宪法），后为德意志帝国成员邦；作为王国延续至1918年。' if NGC in ('merge', 'separate') else
            '1871年终：萨克森成为德意志帝国成员邦；作为王国延续至1918年。')
_sax_k = (' Frederick Augustus III took the title King of Saxony (Peace of Posen, 11 December 1806): a change of title by the same state and '
          'house (v1.7). By Tilsit he was also Duke of Warsaw (1807–1813, personal union).',
          '腓特烈·奥古斯特三世称萨克森国王（1806年12月11日波森和约）：同一国家与王室之称号变更（v1.7）。依提尔西特条约兼任华沙公爵（1807—1813年，共主邦联）。')
if ELECTORS == 'merge':
    _s_en, _s_zh = strip_end(d.spans(SAX)[0]['note_en'], d.spans(SAX)[0]['note_zh'])
    NOTE[SAX] = (_s_en + _sax_k[0], _s_zh + _sax_k[1], *_sax_end)
else:
    NOTE[KSX] = (_sax_k[0].strip(), _sax_k[1], *_sax_end)
NOTE[WUR] = (('Duke Frederick II was raised to elector by the Imperial Recess (1803); the entry starts with it (HRE significance filter, '
              'as Hesse). Nominal start: 1495 (Duchy of Württemberg created at the Diet of Worms; HRE significance filter). King from 1 '
              'January 1806 with sovereignty in the Confederation of the Rhine (v1.7); constitution of 1819.') if FILTER_STARTS else
             'Elector Frederick took the title King of Württemberg (1 January 1806); constitution of 1819.',
             ('腓特烈二世公爵依帝国代表重要决议（1803年）升为选帝侯；本条目自此起算（神圣罗马帝国重要性筛选，同黑森）。名义起始：1495年（沃尔姆斯帝国议会设符腾堡公国；'
              '神圣罗马帝国重要性筛选）。1806年1月1日称王，于莱茵邦联中获主权（v1.7）；1819年宪法。') if FILTER_STARTS else
             '选帝侯腓特烈称符腾堡国王（1806年1月1日）；1819年宪法。',
             'Ends 1871: Württemberg became a member state of the German Empire.', '1871年终：符腾堡成为德意志帝国成员邦。')
NOTE[WAR] = ('Napoleon created the duchy from Prussia\'s Polish partitions by the Treaties of Tilsit (1807) for Frederick Augustus I of '
             'Saxony (personal union), with a constitution and Sejm; enlarged by Austrian Galicia (1809). A French client state, reviewed '
             'under I2 at 2.14.', '拿破仑依提尔西特条约（1807年）以普鲁士所占波兰之地设立公国，授萨克森国王腓特烈·奥古斯特一世（共主邦联），有宪法与议会；1809年得奥属加利西亚之地而扩大。'
             '为法国附庸国，于2.14依I2复核。',
             ('Ends 1813: Russia occupied Warsaw (February 1813) and governed through a Provisional Supreme Council under a Russian governor-'
              'general. Nominally continued until 1815, when the Congress of Vienna divided it (Congress Poland, Posen, Kraków).')
             if WARSAW_END == 1813 else 'Ends 1815: the Congress of Vienna divided the duchy.',
             '1813年终：俄国占领华沙（1813年2月），经俄国总督主持之临时最高委员会统治。名义上延续至1815年，维也纳会议将其瓜分（会议波兰、波森、克拉科夫）。'
             if WARSAW_END == 1813 else '1815年终：维也纳会议瓜分公国。')
_han_end = ('Ends 1866: King George V sided with Austria; Prussia annexed the kingdom after Langensalza.',
            '1866年终：国王格奥尔格五世附奥地利；朗根萨尔察战役后王国为普鲁士吞并。')
if HANOVER == 'merge':
    _h_en, _h_zh = strip_end(d.spans(BRL)[0]['note_en'], d.spans(BRL)[0]['note_zh'])
    NOTE[BRL] = (_h_en + ' Ends 1803: France occupied the electorate and the Convention of Artlenburg disbanded its army (5 July 1803).',
                 _h_zh + '1803年终：法国占领选侯国，阿尔滕堡协定解散其军队（1803年7月5日）。', *_han_end)
else:
    NOTE[KHA] = ('The electorate of Brunswick-Lüneburg, restored in 1813, was raised to the Kingdom of Hanover at the Congress of Vienna '
                 '(12 October 1814); personal union with Britain until 1837.', '1813年复国之不伦瑞克-吕讷堡选侯国于维也纳会议升为汉诺威王国（1814年10月12日）；与英国共主邦联至1837年。', *_han_end)
NOTE[MEC] = (('Duke Frederick Francis I became sovereign when the Empire ended (1806); the entry starts then (HRE significance filter: no '
              'electoral vote). Nominal start: 1701 (Duchy of Mecklenburg-Schwerin formed by the Treaty of Hamburg; HRE significance '
              'filter). The French occupation (Dec 1806 – 1807) lasted under a year; Confederation of the Rhine from 1808; grand duke at '
              'the Congress of Vienna (1815; v1.7).') if FILTER_STARTS else
             'Frederick Francis I was raised to grand duke at the Congress of Vienna (1815).',
             ('弗里德里希·弗朗茨一世公爵于帝国解体时（1806年）获主权；本条目自此起算（神圣罗马帝国重要性筛选：无选侯票）。名义起始：1701年（汉堡条约设梅克伦堡-什未林公国；'
              '神圣罗马帝国重要性筛选）。法国占领（1806年12月—1807年）不足一年；1808年加入莱茵邦联；维也纳会议升为大公（1815年；v1.7）。') if FILTER_STARTS else
             '弗里德里希·弗朗茨一世于维也纳会议升为大公（1815年）。',
             'Ends 1867: Mecklenburg-Schwerin became a member state of the North German Confederation (constitution of 1 July 1867).'
             if NGC in ('merge', 'separate') else 'Ends 1871: Mecklenburg-Schwerin became a member state of the German Empire.',
             '1867年终：梅克伦堡-什未林成为北德意志邦联成员邦（1867年7月1日宪法）。' if NGC in ('merge', 'separate') else
             '1871年终：梅克伦堡-什未林成为德意志帝国成员邦。')
NOTE[CH] = ('After the Sonderbund War (1847) the Diet adopted the Federal Constitution (12 September 1848), which turned the '
            'confederation of cantons into a federal state (R1); revised constitutions of 1874 and 1999. Its collective executive, the '
            'Federal Council, rotates the presidency yearly.', '分离联盟战争（1847年）后联邦议会通过联邦宪法（1848年9月12日），将各州邦联改为联邦国家（R1）；1874年与1999年修宪。'
            '其集体行政机构联邦委员会每年轮任主席。', '', '')
NOTE[AH] = ('The Austro-Hungarian Compromise (1867) restored the Kingdom of Hungary with its own parliament and government and joined it '
            'with the Austrian lands in a real union with a common monarch, army, foreign policy and finances (R1).',
            '奥匈折衷方案（1867年）恢复匈牙利王国之议会与政府，与奥地利诸领地结成共戴一君、共有军队、外交与财政之政合国（R1）。',
            'Ends 1918: the monarchy dissolved in October–November 1918; Charles I renounced participation in government.',
            '1918年终：君主国于1918年10—11月解体；卡尔一世放弃参与国政。')
_ger_en = ('The North German Confederation, a federal state under Prussian leadership, received its constitution on 1 July 1867; the '
           'King of Prussia held the federal presidency. When Baden, Hesse, Württemberg and Bavaria joined, the constitution of '
           '1 January 1871 renamed it German Empire and the king took the title German Emperor (proclaimed at Versailles, 18 January '
           '1871): the same state (v1.7, §3.2). ' if NGC == 'merge' else
           'Formed when Baden, Hesse, Württemberg and Bavaria joined the North German Confederation; Wilhelm I was proclaimed German '
           'Emperor at Versailles (18 January 1871). ')
_ger_zh = ('北德意志邦联为普鲁士主导之联邦国家，1867年7月1日宪法生效；普鲁士国王任联邦主席。巴登、黑森、符腾堡与巴伐利亚加入后，1871年1月1日宪法将其改称德意志帝国，'
           '国王取德意志皇帝称号（1871年1月18日于凡尔赛宣告）：同一国家（v1.7，§3.2）。' if NGC == 'merge' else
           '巴登、黑森、符腾堡与巴伐利亚加入北德意志邦联而成；威廉一世于凡尔赛宣告为德意志皇帝（1871年1月18日）。')
NOTE[GER] = (_ger_en + 'Alsace-Lorraine annexed (1871).', _ger_zh + '1871年吞并阿尔萨斯-洛林。',
             'Ends 1918: the November Revolution proclaimed the republic and Wilhelm II abdicated.', '1918年终：十一月革命宣布共和，威廉二世退位。')
if 'ngc' in NEW:
    NOTE[NEW['ngc']] = ('A federal state under Prussian leadership; constitution in force 1 July 1867. The King of Prussia held the federal '
                        'presidency.', '普鲁士主导之联邦国家；宪法于1867年7月1日生效。普鲁士国王任联邦主席。',
                        'Ends 1871: renamed German Empire when the southern states joined.', '1871年终：南德诸邦加入后改称德意志帝国。')
if NGC in ('merge', 'separate'):
    _p_en, _p_zh = strip_end(d.spans(PRU)[0]['note_en'], d.spans(PRU)[0]['note_zh'])
    NOTE[PRU] = (_p_en, _p_zh, 'Ends 1867: Prussia became the leading member state of the North German Confederation (constitution of '
                 '1 July 1867), which took over its army command and foreign affairs; it remained a kingdom within the Confederation and '
                 'the German Empire until 1918.', '1867年终：普鲁士成为北德意志邦联之主导成员邦（1867年7月1日宪法），邦联接掌其军队统率与外交；作为邦联与德意志帝国内之王国延续至1918年。')
if 'swiss' in NEW:
    NOTE[NEW['swiss']] = ('Napoleon\'s Act of Mediation (19 February 1803) abolished the Helvetic Republic and restored a confederation of '
                          '19 cantons with a diet presided over by the Landammann der Schweiz, the chief magistrate of the year\'s '
                          'directorial canton; a French client state, reviewed under I2 at 2.14. The Diet repealed the Act (29 December '
                          '1813); the Federal Treaty of 22 cantons (7 August 1815) followed, and the Congress of Vienna recognised '
                          'permanent neutrality. A confederation with a standing diet (I5 v1.12); no single head of state after 1813 (A.3).',
                          '拿破仑之《调停法》（1803年2月19日）废除海尔维第共和国，恢复19州邦联，联邦议会由当年主持州首席行政长官“瑞士首席行政长官”主持；为法国附庸国，于2.14依I2复核。'
                          '联邦议会废除该法（1813年12月29日），继以22州之《联邦条约》（1815年8月7日），维也纳会议承认其永久中立。设常设议会之邦联（I5 v1.12）；1813年后无单一国家元首（A.3）。',
                          'Ends 1848: after the Sonderbund War the Federal Constitution created the federal state (12 September 1848).',
                          '1848年终：分离联盟战争后联邦宪法建立联邦国家（1848年9月12日）。')

if NOTES:
    live = alive()
    for pid, base in NOTE.items():
        if pid not in live or not base[0]:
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
                en, zh = (en.strip() + ' ' + e_en).strip(), zh.strip() + e_zh
            span(pid, n, note_en=en.strip(), note_zh=zh.strip())
    for pid in [p for p in B4 + list(NEW.values()) + [GB, AUA] if p in live]:
        for s in d.spans(pid):
            if s['source'] != W:
                span(pid, int(s['span_no']))

    d.set_polity(FR2, founder_en='', founder_zh='', source=W)      # proclaimed by the provisional government
    d.set_polity(FR3, founder_en='', founder_zh='', source=W)      # proclaimed by the Government of National Defence

    def nm(pid, t, en, zh, a='', b='', **kw):
        if pid in live:
            d.add_name(pid, t, en, zh, start=a, end=b, source=W, **kw)
    nm(EMP1, 'official', 'French Empire', '法兰西帝国')
    nm(EMP2, 'official', 'French Empire', '法兰西帝国')
    nm(FR2, 'official', 'French Republic', '法兰西共和国')
    nm(FR3, 'official', 'French Republic', '法兰西共和国')
    nm(RES, 'official', 'Kingdom of France', '法兰西王国')
    nm(JUL, 'official', 'Kingdom of France', '法兰西王国', note_en='Louis Philippe reigned as King of the French', note_zh='路易-菲利普称“法国人的国王”')
    nm(VAL, 'alternative', 'Rhodanic Republic', '罗讷共和国', note_en='République rhodanienne', note_zh='法语 République rhodanienne')
    nm(HKS, 'conventional', 'Hesse-Kassel', '黑森-卡塞尔')
    nm(HKS, 'alternative', 'Kurhessen', '库尔黑森')
    nm(HDA, 'conventional', 'Hesse-Darmstadt', '黑森-达姆施塔特')
    nm(AH, 'official', 'Austro-Hungarian Monarchy', '奥匈君主国')
    nm(AUEp, 'official', 'Empire of Austria', '奥地利帝国', 1804, 1867)
    if AUSTRIA == 'merge':
        nm(AUA, 'official', 'Archduchy of Austria', '奥地利大公国', 1453, 1804)
        nm(AUA, 'historiographic', 'Habsburg Monarchy', '哈布斯堡君主国', 1526, 1867,
           note_en='The Habsburg realms as a whole; the union with Bohemia and Hungary is recorded as U0028',
           note_zh='哈布斯堡诸领地之总称；与波希米亚、匈牙利之联合录为U0028')
    if NETHERLANDS != 'separate':
        if NETHERLANDS == 1813:
            nm(UKN, 'official', 'Sovereign Principality of the United Netherlands', '尼德兰联合主权亲王国', 1813, 1815)
        nm(UKN, 'official', 'Kingdom of the Netherlands', '荷兰王国', 1815, '')
        nm(UKN, 'historiographic', 'United Kingdom of the Netherlands', '尼德兰联合王国', 1815, 1839)
    else:
        nm(UKN, 'official', 'Kingdom of the Netherlands', '荷兰王国')
    if UK == 'merge1707':
        nm(GB, 'official', 'Kingdom of Great Britain', '大不列颠王国', 1707, 1801)
        nm(GB, 'official', 'United Kingdom of Great Britain and Ireland', '大不列颠及爱尔兰联合王国', 1801, 1927)
        nm(GB, 'official', 'United Kingdom of Great Britain and Northern Ireland', '大不列颠及北爱尔兰联合王国', 1927, '')
    if UK == 'merge':
        nm(UK1, 'official', 'United Kingdom of Great Britain and Ireland', '大不列颠及爱尔兰联合王国', 1801, 1927)
        nm(UK1, 'official', 'United Kingdom of Great Britain and Northern Ireland', '大不列颠及北爱尔兰联合王国', 1927, '')
    if ELECTORS == 'merge':
        nm(BAV, 'official', 'Electorate of Bavaria', '巴伐利亚选侯国', 1623, 1806)
        nm(BAV, 'official', 'Kingdom of Bavaria', '巴伐利亚王国', 1806, 1871)
        nm(SAX, 'official', 'Electorate of Saxony', '萨克森选侯国', 1356, 1806)
        nm(SAX, 'official', 'Kingdom of Saxony', '萨克森王国', 1806, d.spans(SAX)[-1]['end'])
    if HANOVER == 'merge':
        nm(BRL, 'official', 'Electorate of Brunswick-Lüneburg', '不伦瑞克-吕讷堡选侯国', 1692, 1814)
        nm(BRL, 'official', 'Kingdom of Hanover', '汉诺威王国', 1814, 1866)
    if NGC == 'merge':
        nm(GER, 'official', 'North German Confederation', '北德意志邦联', 1867, 1871)
        nm(GER, 'official', 'German Empire', '德意志帝国', 1871, 1918, note_en='Deutsches Reich', note_zh='德语 Deutsches Reich')
    if FILTER_STARTS:
        nm(WUR, 'official', 'Electorate of Württemberg', '符腾堡选侯国', 1803, 1806)
        nm(WUR, 'official', 'Kingdom of Württemberg', '符腾堡王国', 1806, 1871)
        nm(BAD, 'official', 'Electorate of Baden', '巴登选侯国', 1803, 1806)
        nm(BAD, 'official', 'Grand Duchy of Baden', '巴登大公国', 1806, 1871)
        nm(MEC, 'official', 'Duchy of Mecklenburg-Schwerin', '梅克伦堡-什未林公国', 1806, 1815)
        nm(MEC, 'official', 'Grand Duchy of Mecklenburg-Schwerin', '梅克伦堡-什未林大公国', 1815, d.spans(MEC)[-1]['end'])
    if 'swiss' in NEW:
        nm(NEW['swiss'], 'official', 'Swiss Confederation', '瑞士邦联', note_en='Schweizerische Eidgenossenschaft', note_zh='德语 Schweizerische Eidgenossenschaft')
    CODES = {EMP1: 'FRA;BEL;NLD;LUX;DEU;ITA;CHE;HRV;SVN;MCO', AUEp: 'AUT;CZE;HUN;SVK;SVN;HRV;POL;UKR;ITA;ROU;SRB',
             AH: 'AUT;HUN;CZE;SVK;SVN;HRV;BIH;POL;UKR;ROU;ITA;SRB;MNE', HOL: 'NLD;DEU', WAR: 'POL'}
    if AUSTRIA == 'merge':
        CODES[AUA] = 'AUT;CZE;HUN;SVK;SVN;HRV;POL;UKR;ITA;ROU;SRB;BEL'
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


for pid in (GB, AUA, BAVp, SAXp, HANp, PRU, MEC, HKS, LUX, UKN, NL, BEL, NOR, GER, WAR, EMP1, RES, WUR, BAD):
    if pid in alive():
        fit_ranges(pid, 'ranges follow the spans after S52')

d.save()
print('S52 done; polities:', len(d.t['polities']), 'unions:', len(d.t['unions']))
