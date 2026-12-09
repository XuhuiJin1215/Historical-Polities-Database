"""S450 - Stage M1g-6: the M1g close. Displayed texts cleared of the method references V48 did not detect, session codes out of
the source citations, the notes the site used to hide written for readers, the S448 placement reasons restored.

Decisions (notes/sessions/2026-12-05-S450-M1g6-close-plan.md; D1-D9 all a, Xuhui: "All approved."; W11):
  D1 the method references V48 missed (A test, the rung, the ladder, rubric anchors, numbered rules, file names, the commandery
     unit keys and earlier values), EN and ZH together, by rule plus the hand texts of changes/S450_M1g6_edits.py;
  D2 session codes out of sources.citation (the accessed date stays); D3 V48 extended, V48 and V50 errors (scripts/validate.py);
  D4 the notes behind the site's internalNote() written for readers (the site shows stored text from S450);
  S448 D3 a the placement reasons restored in the source notes.
Run from the repo root:  python changes/S450_M1g6_close.py [--dry] [--diff FILE]
"""
import collections, csv, re, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
from validate import DISPLAY_TEXT, display_key, code_hits
import S450_M1g6_edits as H

SES = 'S450'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
R = {'D1': 'M1g-6: method reference or file name out of a displayed text (S450 D1 a)',
     'D2': 'M1g-6: session code out of the citation; the accessed date stays (S450 D2 a)',
     'D4': 'M1g-6: note written for readers; the site no longer hides it (S450 D4 a)',
     'P': 'M1g-6: placement reason restored in plain words (S448 D3 a, S450)',
     'D6': 'M1g-6: fault found by the close sample, fixed as a pattern (S450 D6 a)'}

d = Data('.', session=SES)
stats = collections.Counter(); diff = []

def put(path, r, base, en, zh, why, cls):
    name = path[:-4].replace('data/', '') if path.startswith('data/') else path[:-4]
    for lang, v in (('en', en), ('zh', zh)):
        if v is None or f'{base}_{lang}' not in r or r[f'{base}_{lang}'] == v:
            continue
        old, r[f'{base}_{lang}'] = r[f'{base}_{lang}'], v
        d._touch(name)
        d._note('set_text', display_key(path, r), f'{path} {base}_{lang} was: {old or "∅"}. {R[why]}', '')
        stats[f'{cls}: {path.split("/")[-1]}'] += 1
        diff.append({'class': cls, 'table': path, 'id': display_key(path, r), 'column': f'{base}_{lang}', 'old': old, 'new': v})

def tidy(s):
    s = re.sub(r'\s+([.,;:])', r'\1', s)
    s = re.sub(r'\s{2,}', ' ', s)
    s = s.replace('..', '.').replace('。。', '。').replace('，。', '。').replace('；。', '。')
    return s.strip()

def subs(t, rules):
    for a, b in rules:
        t = re.sub(a, b, t)
    return t

# ---------------------------------------------------------------- D1: rating lines
for r in d.t['ratings']:
    for b in DISPLAY_TEXT['data/ratings.csv']:
        en, zh = r[f'{b}_en'], r[f'{b}_zh']
        key = (r['scope_id'], b)
        if key in H.RATING_TEXT:
            ne, nz = H.RATING_TEXT[key]
        else:
            ne, nz = tidy(H.RATING_PAREN.sub('', en)) if en else en, tidy(H.RATING_PAREN.sub('', zh)) if zh else zh
            if ne == tidy(en): ne = en
            if nz == tidy(zh): nz = zh
        put('data/ratings.csv', r, b, ne, nz, 'D1', 'rating method reference')

# ---------------------------------------------------------------- D1: phases (rubric anchors)
for r in d.t['phases']:
    ne, nz = r['note_en'], r['note_zh']
    for a, b in H.PHASE_SUBS:
        ne, nz = ne.replace(a, b), nz.replace(a, b)
    put('data/phases.csv', r, 'note', ne, nz, 'D1', 'rubric anchor')

# ---------------------------------------------------------------- D1: commandery measure notes
RX_EN = re.compile(r'^(?P<cal>Calibration: .*?\. )?Estimate by commandery count: (?P<desc>.+?)\. Units: .*?\. Each unit is measured as '
                   r'fractions of modern prefecture-level cities \(notes/review/S91a-commandery-proxies\.csv\); about ±20–25%\. '
                   r'Previous value: .*?km²\. (?P<pop>Population derived: .*)$')
RX_ZH = re.compile(r'^(?P<cal>校验：.*?。)?按郡计数估计：(?P<desc>.+?)。单元：.*?。各单元以今地级市之比例计（notes/review/S91a-commandery-'
                   r'proxies\.csv），误差约±20—25%。原值：.*?km²。(?P<pop>人口为推算：.*)$')
for r in d.t['measures']:
    en, zh = r['note_en'], r['note_zh']
    if 'Units:' not in en:
        continue
    me, mz = RX_EN.match(en), RX_ZH.match(zh)
    if not me or not mz or me.group('desc') not in H.COMMANDERY_ZH:
        raise SystemExit(f'commandery note not matched: {r["scope_id"]}')
    cal_en = (me.group('cal') or '').replace('all units together', 'all commanderies together')
    cal_zh = (mz.group('cal') or '').replace('全部单元合计', '诸郡合计')
    ne = (f'{cal_en}Estimate by commandery count: {me.group("desc").replace("every unit:", "every commandery:")}. Each commandery is measured as fractions of modern '
          f'prefecture-level cities; about ±20–25%. {me.group("pop")}')
    nz = f'{cal_zh}按郡计数估计：{H.COMMANDERY_ZH[me.group("desc")]}。各郡以今地级市之比例计，误差约±20—25%。{mz.group("pop")}'
    put('data/measures.csv', r, 'note', ne, nz, 'D1', 'commandery note')

# ---------------------------------------------------------------- D1: numbered rules, rubric quotes and file names, every table
for path, bases in DISPLAY_TEXT.items():
    if path == 'data/ratings.csv':
        continue
    name = path[:-4].replace('data/', '') if path.startswith('data/') else path[:-4]
    for r in d.t[name]:
        for b in bases:
            en, zh = r.get(f'{b}_en', ''), r.get(f'{b}_zh', '')
            ne, nz = subs(en, H.TEXT_SUBS) if en else en, subs(zh, H.TEXT_SUBS) if zh else zh
            put(path, r, b, ne, nz, 'D1', 'numbered rule or file name')

# ---------------------------------------------------------------- D4: capital letters the site used to add (EN remarks and notes)
for path, bases in DISPLAY_TEXT.items():
    name = path[:-4].replace('data/', '') if path.startswith('data/') else path[:-4]
    for r in d.t[name]:
        for b in bases:
            if b == 'source_note' or f'{b}_en' not in r:
                continue
            ne = H.capitalise(r[f'{b}_en'])
            put(path, r, b, ne, None, 'D4', 'capital letter')

# ---------------------------------------------------------------- D4: notes the site used to hide
for r in d.t['polity_names']:
    if 'name-uniqueness check' in r['note_en']:
        t = H.name_note(r['note_en'], r['note_zh'])
        if not t:
            raise SystemExit(f'name note not matched: {r["polity_id"]} {r["note_en"]}')
        put('data/polity_names.csv', r, 'note', t[0], t[1], 'D4', 'name note')
for r in d.t['polities']:
    if r['polity_id'] in H.POLITY_NOTES:
        put('data/polities.csv', r, 'note', *H.POLITY_NOTES[r['polity_id']], 'D4', 'polity note')

# ---------------------------------------------------------------- rulers: placement reasons, hand texts
for r in d.t['rulers']:
    rid = r['ruler_id']
    if rid in H.RULER_TEXT:
        x = H.RULER_TEXT[rid]
        for base in ('note', 'source_note'):
            if f'{base}_en' in x or f'{base}_zh' in x:
                put('data/rulers.csv', r, base, x.get(f'{base}_en'), x.get(f'{base}_zh'), 'D1', 'ruler text')
    if rid in H.PLACEMENT:
        pe, pz = H.PLACEMENT[rid]
        se, sz = r['source_note_en'], r['source_note_zh']
        if pe not in se:
            se = (se.rstrip('. ') + '. ' if se else '') + pe
            sz = (sz.rstrip('。 ') + '。' if sz else '') + pz
            put('data/rulers.csv', r, 'source_note', se, sz, 'P', 'placement reason')

# ---------------------------------------------------------------- D6: the patterns found by the close sample
for path, bases in DISPLAY_TEXT.items():
    name = path[:-4].replace('data/', '') if path.startswith('data/') else path[:-4]
    for r in d.t[name]:
        k = display_key(path, r)
        for b in bases:
            if f'{b}_en' not in r:
                continue
            ne, nz = r[f'{b}_en'], r[f'{b}_zh']
            ne, nz = subs(ne, H.TEXT_SUBS2) if ne else ne, subs(nz, H.TEXT_SUBS2) if nz else nz
            for old, new in H.REMNANT.get(k, []):
                ne, nz = ne.replace(old, new), nz.replace(old, new)
            put(path, r, b, ne, nz, 'D6', 'sample pattern')
for r in d.t['rulers']:
    ne, nz, se, sz = H.ruler_fix(r)
    x = H.RULER_TEXT2.get(r['ruler_id'], {})
    ne, nz = x.get('note_en', ne), x.get('note_zh', nz)
    se, sz = x.get('source_note_en', se), x.get('source_note_zh', sz)
    put('data/rulers.csv', r, 'note', ne, nz, 'D6', 'sample pattern: ruler')
    put('data/rulers.csv', r, 'source_note', se, sz, 'D6', 'sample pattern: ruler')

# ---------------------------------------------------------------- D2: source citations (logged as set_citation)
for r in d.t['sources']:
    c = r['citation']
    n = H.clean_cite(c)
    for sid, (a, b) in ((k, v) for k, vs in H.CITE_HAND.items() if k == r['source_id'] for v in vs):
        n = n.replace(a, b)
    if n != c:
        d.set_citation(r['source_id'], n, reason=R['D2'])
        stats['citation'] += 1
        diff.append({'class': 'citation', 'table': 'data/sources.csv', 'id': r['source_id'], 'column': 'citation', 'old': c, 'new': n})

# ---------------------------------------------------------------- report
for k, v in sorted(stats.items()):
    print(f'  {k:55s} {v:6d}')
print(f'  cells written: {sum(v for k, v in stats.items())}')
left = []
for r in d.t['sources']:
    if code_hits(r['citation']):
        left.append(f"sources {r['source_id']}: {', '.join(code_hits(r['citation']))}")
print(f'  citations still carrying a code: {len(left)}'); [print('    ' + x) for x in left]
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
# ---------------------------------------------------------------- D3: reviewed false hits of the extended detector
ACCEPT = [
    ['V48', 'P02435#1', '象形文字阶梯）', 'the Hieroglyphic Stairway of Dos Pilas (a monument), not the rating ladder', SES],
    ['V48', 'hindi_film_ussr', 'screened', 'films screened in Soviet cinemas, not a screening of this database', SES],
    ['V48', 'news_2026_b25', 'B92', 'B92 is a Serbian broadcaster, not a batch code', SES],
    ['V48', 'semi_presidential_independent_c3', '§36', 'section 36 of the Finnish Form of Government of 1919, quoted by the source', SES],
]
if not DRY:
    ap = 'docs/accepted-warnings.csv'
    with open(ap, encoding='utf-8', newline='') as f:
        have = {(r['check'], r['id'], r['match']) for r in csv.DictReader(f)}
    new = [a for a in ACCEPT if tuple(a[:3]) not in have]
    if new:
        with open(ap, 'a', encoding='utf-8', newline='') as f:
            csv.writer(f, lineterminator='\n').writerows(new)
        print(f'  wrote {ap} (+{len(new)} rows)')
    d.save()
