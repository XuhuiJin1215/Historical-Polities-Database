"""S373 — Stage 3 close session C7, calibration I (mechanical): V16 and V28 by rule, the D11 certainty rule, the Odrysian partition.

Scope (S366 D5 a; roadmap "Stage 3 close"): the 616 V16 (duration window) and 590 V28 (area or population within 10 % of a grade
threshold) warnings are settled by rule: the stored dates and figures decide and the warning is accepted in docs/accepted-warnings.csv
with its reason, except the rows on the S/A line that are only weakly founded, which stay open for hand review in C8. The era report,
drift list and calibration worklist are written by notes/scripts/s373_c7_screen.py (read-only). The Odrysian partition of 360 BCE
(S252 §4) is decided.

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-02-S373-C7.md):
  D1  The rule: 'a' the stored dates and figures decide; each warning accepted with a generated reason naming the window or method;
      the value or age is part of the `match`, so any later change re-opens it | 'b' a single blanket row per check.
  D2  Standards §7b D11: an `estimate` within ±10 % of a threshold must be `disputed`. 51 population cells are `estimate` with certainty
      probable or certain: 'a' each read against its note: 48 are UN series, census or statistical-office figures or interpolations
      between them, so the method is corrected by D10 (published 33, census 6, derived 9); the 3 rough estimates become disputed |
      'b' all 51 set to disputed | 'c' left as they are (accepted with the same reason).
  D3  Hand review: 'a' only the S/A line (the S threshold: 500 years, 10 million km², 100 million people), and only where the founding
      is weak (V28 disputed; V16 on a polity with a disputed span): 33 warnings held open for C8 | 'b' the A threshold too (200 years,
      3 million km², 30 million people) on the same test: +91 held (V16 60, V28 31) | 'c' none held (every warning accepted).
  D4  The carried borderline lists of G17–G20 (roadmap): 'a' treated by the same rule (of the 34 named phases, 29 accepted, 5 no
      longer warned after D2; none in the D3 set) | 'b' all held open for C8–C10 (+29).
  D5  The Odrysian kingdom 360–341 BCE: 'a' one polity to 341 with the three kings as concurrent rows (S284 R3 a: the three were of
      three different lines, not heirs dividing Cotys I's inheritance, and Cersobleptes pursued the undivided monarchy; neither the
      western nor the central line held its own succession for about 25 years); notes updated | 'b' the kingdom ends in 357 (the sworn
      division recognised by Athens) and three kingdoms are added (+3 polities, about +3 phases).
Run from the repo root:  python changes/S373_C7_calibration_I.py   then  python scripts/validate.py
"""
import os, sys, re, csv, subprocess, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S373'
d = Data('.', session=SES)

# ------------------------------------------------------------------ sources
d.add_source('odrysian_division_c7',
             'Rhodes & Osborne, Greek Historical Inscriptions 404–323 BC, no. 47 (IG II² 126 + Matthaiou): the Athenian alliance of 357 BCE '
             'with Berisades son of [Seuthes], Amadocus son of Amadocus I and Cersobleptes son of Cotys (Attic Inscriptions Online); '
             'Demosthenes 23 (Against Aristocrates) 8–10 (Perseus): three kings instead of one after Cotys, the plan to make Cersobleptes '
             'sole king, and his war on the sons of Berisades and on Amadocus in breach of a sworn treaty; English Wikipedia "Amadocus II", '
             '"Cersobleptes", "Cotys I (Odrysian)" (search extracts, S373)',
             'https://www.atticinscriptions.com/inscription/RO/47', '2026-12-02',
             'The three kings were of three lines (sons of Seuthes, of Amadocus I and of Cotys I); the division of 357 was forced on '
             'Cersobleptes by rivals with Athenian support, and he warred to undo it; Philip II ended the western line c. 356–347 and the '
             'central and eastern lines by 341.')

# ------------------------------------------------------------------ D2 a: standards §7b D11/D10 on cells labelled `estimate` near a threshold
# Each cell was read against its note: most are UN series, census or statistical-office figures, or interpolations between them, that
# were entered as `estimate`. The method is set by D10 (published > census > derived); only the rough estimates become disputed (D11).
AREA_T, POP_T = (1e7, 3e6, 1e6, 1e5), (1e8, 3e7, 1e7, 3e6)
PUB, CEN, DER, DIS = 'published', 'census', 'derived', 'disputed'
D11 = {  # scope -> new population method, or DIS for certainty disputed
    'P00339-08': DIS,   # France 1789: "rough estimate"
    'P00927-16': PUB,   # Clio-Infra series
    'P00975-14': PUB, 'P00975-19': PUB,                       # Gapminder/UN series
    'P00986-18': PUB, 'P00991-05': PUB, 'P00991-17': PUB,     # the UN series
    'P00989-22': DER,   # interpolated between UN estimates
    'P00990-03': PUB,   # series value (Lovell and Lutz)
    'P00991-16': DER, 'P00992-12': DER, 'P00992-19': DER, 'P01022-09': DER, 'P01135-01': DER,   # interpolated between counts
    'P01000-10': PUB, 'P01150-01': PUB, 'P01158-06': PUB, 'P01165-06': PUB, 'P01165-07': PUB, 'P01165-08': PUB, 'P01165-09': PUB,
    'P01165-10': PUB, 'P01166-10': PUB, 'P01167-10': PUB, 'P01168-06': PUB, 'P01168-07': PUB, 'P01172-03': PUB, 'P01174-07': PUB,
    'P01175-07': PUB, 'P01176-08': PUB, 'P01176-09': PUB, 'P01177-06': PUB, 'P01178-03': PUB, 'P01180-02': PUB, 'P01195-08': PUB,
    'P01237-04': PUB, 'P01332-07': PUB, 'P01334-01': PUB, 'P01334-02': PUB, 'P01341-03': PUB,          # UN estimates or projections
    'P01020-04': CEN,   # the census of 1860
    'P01049-06': CEN, 'P01069-01': CEN, 'P01113-04': CEN, 'P01336-03': CEN, 'P01336-04': CEN,   # statistical-office estimates
    'P01178-10': DER, 'P01647-02': DER,   # projected or interpolated from the UN series
    'P01328-01': DER,   # sum of the 1991 census figures
    'P01055-02': DIS,   # "estimate" for 1984
    'P01342-24': DIS,   # 28.5 million carried to 2026; enwiki also gives 31.8 million
}
seen = set()
for m in sorted(d.t['measures'], key=lambda r: r['scope_id']):
    for name, col, thr, mult in (('area', 'area_kkm2', AREA_T, 1e3), ('population', 'population_m', POP_T, 1e6)):
        if m[f'{name}_method'] != 'estimate' or not m[col] or m[f'{name}_certainty'] == 'disputed':
            continue
        v = float(m[col]) * mult
        near = [t for t in thr if t / 1.1 <= v <= t * 1.1]
        if not near:
            continue
        sid = m['scope_id']
        assert name == 'population' and sid in D11, f'D2: {sid} {name} not classified'
        seen.add(sid)
        if D11[sid] == DIS:
            d.set_measure(sid, reason=f'standards §7b D11: a rough estimate within ±10 % of the threshold {near[0]:,.0f} is disputed '
                                      f'(C7, S373 D2 a)', population_certainty=DIS)
        else:
            d.set_measure(sid, reason=f'standards §7b D10: the note shows a {D11[sid]} figure, entered as estimate; method corrected '
                                      f'(near the threshold {near[0]:,.0f}; C7, S373 D2 a)', population_method=D11[sid])
assert seen == set(D11), sorted(set(D11) - seen)
print(f'D2: {len(seen)} cells: ' + ', '.join(f'{k} {sum(v == k for v in D11.values())}' for k in (PUB, CEN, DER, DIS)))

# ------------------------------------------------------------------ D5 a: the Odrysian kingdom stays one polity to 341
OLD_EN = '(kept as one polity with concurrent kings, the legacy reading; the partition reading is noted for the Stage 3 close)'
NEW_EN = ('(one polity with concurrent kings, decided at the Stage 3 close (C7, S373 D5 a) under S284 R3 a: the three kings were of three '
          'lines, sons of Seuthes, of Amadocus I and of Cotys I, not heirs dividing an inheritance; the division sworn with Athens in 357 '
          'was forced on Cersobleptes, who warred to restore the undivided monarchy (Demosthenes 23.8–10), and neither the western nor the '
          'central line kept its own succession for about 25 years)')
OLD_ZH = '（按旧有读法作一政权并录同时诸王；分裂之读法留待第三阶段收尾时讨论）'
NEW_ZH = ('（作一政权并录同时诸王，第三阶段收尾时议定（C7，S373 D5 a），依S284 R3 a：三王分属三支——塞乌忒斯之子、阿马多库斯一世之子、'
          '科提斯一世之子——并非继承人分割遗产；前357年与雅典盟誓之分治乃凯尔索布勒普忒斯为对手所迫，其后仍兴兵以图恢复一统（德摩斯梯尼'
          '第23篇第8—10节）；西部与中部两支各自之继承皆不及约25年）')
sp = d.spans('P00090')[0]
assert OLD_EN in sp['note_en'] and OLD_ZH in sp['note_zh'], 'P00090 span note changed since S252'
d.set_span('P00090', 1, source='enwiki;ebsco_thrace;odrysian_division_c7',
           note_en=sp['note_en'].replace(OLD_EN, NEW_EN), note_zh=sp['note_zh'].replace(OLD_ZH, NEW_ZH))
d.set_phase('P00090-02', source='odrysian_division_c7', reason='C7 (S373 D5 a)',
            note_en="From Cotys I's murder (360): Cersobleptes in the east, Berisades and then Cetriporis in the west, Amadocus II and then "
                    "Teres III in the centre, under the division sworn with Athens in 357 (Rhodes & Osborne 47), which Cersobleptes warred "
                    "to undo; Philip II's campaigns of 356, 352 and 346, until his conquest of Thrace (342–341). One polity with concurrent "
                    "kings (S284 R3 a; C7, S373).",
            note_zh='自科提斯一世遇刺（前360年）起：凯尔索布勒普忒斯据东部，贝里萨德斯及其后凯特里波里斯据西部，阿马多库斯二世及其后'
                    '忒勒斯三世据中部，依前357年与雅典盟誓之分治（Rhodes & Osborne 47），凯尔索布勒普忒斯则兴兵欲推翻之；腓力二世'
                    '前356、前352与前346年之征伐，至其征服色雷斯（前342—前341年）止。作一政权并录同时诸王（S284 R3 a；C7，S373）。')
d.save()

# ------------------------------------------------------------------ D1 a, D3 a, D4 a: V16 and V28 accepted by rule
out = subprocess.run([sys.executable, os.path.join('scripts', 'validate.py'), '--max', '100000'], capture_output=True, text=True).stdout
msgs = collections.defaultdict(list)
cur = None
for line in out.splitlines():
    mm = re.match(r'\s*(V\d+) ', line)
    if mm:
        cur = mm.group(1)
        continue
    if cur in ('V16', 'V28') and line.startswith('       - '):
        msgs[cur].append(line[9:])

DUR_T = (500, 200, 100, 50)
def grade(v, t):
    for g, x in zip('SABC', t):
        if v >= x:
            return g
    return 'D'
WIN = {10: 'c. (±10 years)', 9: 'decade', 99: 'century (±99 years)'}
disputed_span = collections.defaultdict(bool)
for s in d.t['spans']:
    if s['certainty'] == 'disputed':
        disputed_span[s['polity_id']] = True

acc, hold = [], []
for m in msgs['V16']:
    sid, age, w, lo, hi = re.match(r'(P\d{5}(?:-\d{2})?): duration (-?\d+) ± (\d+) years could change the grade \((\w)–(\w)\)', m).groups()
    age, w = int(age), int(w)
    g = grade(age, DUR_T)
    if 'S' in (lo, hi) and disputed_span[sid.split('-')[0]]:
        hold.append({'check': 'V16', 'phase_id': sid, 'message': m,
                     'why': 'S/A line; the polity has a disputed span (S373 D3 a)', 'session': 'C8'})
        continue
    acc.append({'check': 'V16', 'id': sid, 'match': f'duration {age} ± {w} years',
                'reason': f'stored dates decide (S366 D5 a; standards §6.1, the stored year is the best estimate): the {WIN.get(w, f"±{w}")} '
                          f'window spans {lo}–{hi}; Duration {g} kept by rule (S373 D1 a)',
                'session': SES})
for m in msgs['V28']:
    sid, name, val, thr, meth, cert = re.match(
        r'(P\d{5}(?:-\d{2})?): (area|population) ([\d.]+) within 10% of the threshold ([\d,]+) \((\w+), certainty (\w+)\)', m).groups()
    s_line = (name == 'area' and thr == '10,000,000') or (name == 'population' and thr == '100,000,000')
    if s_line and cert == 'disputed':
        hold.append({'check': 'V28', 'phase_id': sid, 'message': m, 'why': 'S/A line; disputed figure (S373 D3 a)', 'session': 'C8'})
        continue
    unit = 'thousand km²' if name == 'area' else 'million'
    if cert == 'disputed':
        why = f'{meth} figure marked disputed (standards §7b D11)'
    else:
        why = f'{meth} figure, certainty {cert}: D11 is met by the method'
    acc.append({'check': 'V28', 'id': sid, 'match': f'{name} {val} within',
                'reason': f'{why}; the stored figure ({val} {unit}, threshold {thr}) decides the grade (S366 D5 a); a published figure '
                          f're-opens it (S373 D1 a)',
                'session': SES})

path = os.path.join('docs', 'accepted-warnings.csv')
with open(path, encoding='utf-8', newline='') as f:
    old = list(csv.DictReader(f))
old = [r for r in old if r['session'] != SES]                      # idempotent on a re-run
COLS = ['check', 'id', 'match', 'reason', 'session']
with open(path, 'w', encoding='utf-8', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=COLS, lineterminator='\n')
    wr.writeheader()
    wr.writerows(old)
    wr.writerows(sorted(acc, key=lambda r: (int(r['check'][1:]), r['id'], r['match'])))
print(f'wrote {path}: {len(old)} earlier rows + {len(acc)} new '
      f'(V16 {sum(r["check"] == "V16" for r in acc)}, V28 {sum(r["check"] == "V28" for r in acc)})')

hp = os.path.join('..', 'notes', 'review', 'S373-C7-hand-review.csv')
os.makedirs(os.path.dirname(hp), exist_ok=True)
with open(hp, 'w', encoding='utf-8', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=['check', 'phase_id', 'message', 'why', 'session'], lineterminator='\n')
    wr.writeheader()
    wr.writerows(sorted(hold, key=lambda r: (r['check'], r['phase_id'])))
print(f'wrote {hp}: {len(hold)} warnings held for hand review in C8 '
      f'(V16 {sum(r["check"] == "V16" for r in hold)}, V28 {sum(r["check"] == "V28" for r in hold)})')
