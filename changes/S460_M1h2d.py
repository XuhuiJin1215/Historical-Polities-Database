"""S460 - Stage M1h-2d: the 200 fresh samples (seed 459) read, the families they showed fixed across h2, and the full read
of event notes E03044-E04546 with the notes of those events' polities (data/events.csv, data/event_polities.csv,
data/ratings.csv, data/phases.csv: Chinese, with the English only where the "is/are named" tick is rewritten, a method
note is removed or a plain English error is corrected).

Decisions (proposal of this session, D1-D10 all a; report notes/sessions/2026-12-06-S460-M1h2d.md):
  Military and Social welfare closed to the h2 close sample after their family fixes (D1); the "is/are named" tick in the
  grade lines written "is/are recorded", the Chinese 写明 as 记有 / 有记载 (D2); pronoun 之 before an opening bracket read
  and rewritten (D3); names as in the polity labels and ruler rows across h2: 文莱 (浡泥 kept once as the Ming name), 包尔,
  苏摩湿伐罗一世, 伊儿汗国, 拜伯尔斯, 阿塔贝格, 立窝尼亚, 伊凡三世, 卡尔十二世, 撒鲁尔王朝, 巴文德王朝 ... (D4, N2); event notes
  E03044-E04546 read in full EN beside ZH, one-character classical verbs in modern form, dynasties with a bare 家 as
  X王朝/X家族, ibn written 伊本 outside reference-work forms (D5-D8); the event-polity notes of those events (D9).
No fact, date or grade changes. Each change is logged with the old text.
Run from the repo root:  python changes/S460_M1h2d.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S460_M1h2d_fixes as H

SES = 'S460'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'D2': 'the rubric tick "is/are named" written "is/are recorded"; Chinese 写明 as 记有 / 有记载 (S460 D2)',
       'D3': 'register: pronoun 之 (also before a bracket) or two 之 in a clause rewritten in modern Chinese (N1; S460 D3)',
       'D8': 'sample fault: meaning or register corrected (N1, N3)',
       'N2': 'names as in the ruler rows, polity labels and the glossary (standards §8 rule 9 N2; S460 D4)',
       'EV': 'event note read in full EN beside ZH: register, names, meaning or form corrected (N1-N4; S460 D5-D9)'}
KEYCOL = {'data/phases.csv': 'phase_id', 'data/events.csv': 'event_id', 'data/ratings.csv': 'scope_id'}

d = Data('.', session=SES)
def rowkey(path, r):
    if path == 'data/event_polities.csv':
        return f"{r['event_id']}|{r['polity_id']}|{r['role']}"
    return r[KEYCOL[path]]
index = {}
for path in sorted({c[0] for c in H.CELLS}):
    index[path] = {rowkey(path, r): r for r in d.t[path[5:-4]]}

stats = collections.Counter(); diff = []
for path, key, col, old, new, cls in H.CELLS:
    r = index[path].get(key)
    if r is None:
        raise SystemExit(f'{path} {key}: no such row')
    if r[col] != old:
        raise SystemExit(f'{path} {key} {col}: is {r[col]!r}, expected {old!r}')
    r[col] = new
    d._touch(path[5:-4])
    why = '; '.join(WHY[c] for c in cls.split('+'))
    d._note(f'set_{col}', key, f'{path} {col} was: {old or "∅"}. M1h-2d: {why}', '')
    for c in cls.split('+'):
        stats[(path, col.rsplit('_', 1)[-1], c)] += 1
    diff.append({'class': cls, 'table': path, 'id': key, 'column': col, 'old': old, 'new': new})

print(f'{SES}: {len(diff)} changes')
for (p, l, k), v in sorted(stats.items()):
    print(f'  {p:<26} {l:<3} {k:<5} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
