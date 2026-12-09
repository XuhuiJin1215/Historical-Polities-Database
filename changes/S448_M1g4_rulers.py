"""S448 - Stage M1g-4: ruler notes split into a remark (note_*) and a source note (source_note_*), and the Appendix A
references, vocabulary IDs and bare field names cleared from every displayed text.

Decisions (notes/sessions/2026-12-05-S448-M1g4-plan.md; D1-D12 all a; W11):
  D2 the dividing line (standards v1.70 A.1): remark = what the ruler was or did; source note = where the row was read,
     what each source gives, disagreements, dating evidence, how the stored years were chosen;
  D3 a source head's tail read by D2; D4 month dates that one source gives or all agree on copied into the remark;
  D5 earlier versions of this database dropped, notes on the row against the reign kept in the source note;
  D6 attributions inside a remark moved to the source note; D7 Appendix A references, vocabulary IDs (and the bare
  field names found with them) cleared in all tables, V48 extended; D8 EN and ZH split apart and paired;
  D10 V49 (pairs) and V50 (source names in remarks, transitional until S450).
Method: scripts/m1g_split.py (the rule, with its EN-led pairing of segments), then the rows read by hand in
changes/S448_M1g4_edits.py (HAND codes, OVER full texts).
Run from the repo root:  python changes/S448_M1g4_rulers.py [--dry] [--diff FILE] [--left FILE]
"""
import collections, csv, re, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
from validate import DISPLAY_TEXT, row_key, display_key
import m1g_split as M
import S448_M1g4_edits as HAND

SES = 'S448'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
LEFT = sys.argv[sys.argv.index('--left') + 1] if '--left' in sys.argv else None
REASON_R = 'M1g-4: ruler note split into remark and source note (S448 D2-D8 a; scripts/m1g_split.py, hand codes)'
REASON_C = 'M1g-4: Appendix A references, vocabulary IDs and field names out of a displayed text (S448 D7 a)'

d = Data('.', session=SES)
M.load_vocab('.')
stats = collections.Counter(); diff = []; left = []

def put(path, r, base, en, zh, reason):
    """edit_ops.Data.set_text for a row already in hand (set_text searches the table per call: too slow for 30,000 rows);
    same log line and the same save-time guard."""
    name = path[:-4].replace('data/', '') if path.startswith('data/') else path[:-4]
    for lang, v in (('en', en), ('zh', zh)):
        if r[f'{base}_{lang}'] == v: continue
        old, r[f'{base}_{lang}'] = r[f'{base}_{lang}'], v
        d._touch(name)
        d._note('set_text', display_key(path, r), f'{path} {base}_{lang} was: {old or "∅"}. {reason}', '')

def same_text(a, b):
    return a.strip().rstrip('.。') == b.strip().rstrip('.。')

# ---------------------------------------------------------------- rulers
for r in d.t['rulers']:
    rid = r['ruler_id']; en, zh = r['note_en'], r['note_zh']
    if r['source_note_en'] or r['source_note_zh'] or (rid in HAND.OVER and en == HAND.OVER[rid][0] and zh == HAND.OVER[rid][2]):
        stats['already split'] += 1          # a second run writes nothing
        continue
    if rid in HAND.OVER:
        t = M.Result(True, *HAND.OVER[rid], 'hand (full text)')
    elif rid in HAND.HAND:
        v = HAND.HAND[rid]
        try:
            t = M.split_coded(en, zh, v[0], v[1], v[2] if len(v) > 2 else '')
        except ValueError:                   # the codes no longer fit: the row was split by an earlier run
            stats['already split'] += 1
            continue
    else:
        t = M.split(en, zh)
        if not t.ok:
            left.append({'ruler_id': rid, 'why': t.why, 'note_en': en, 'note_zh': zh}); stats['left'] += 1
            continue
    kind = t.why.split(' ')[0] if t.why.startswith(('hand', 'EN-led')) else 'rule'
    stats['class: ' + t.why] += 1
    if t.why == 'empty':
        continue
    rem_en, rem_zh, src_en, src_zh = t.rem_en, t.rem_zh, t.src_en, t.src_zh
    if not src_en and not src_zh and same_text(rem_en, en) and same_text(rem_zh, zh):
        stats['unchanged'] += 1
        continue
    if bool(rem_en) != bool(rem_zh) or bool(src_en) != bool(src_zh):
        left.append({'ruler_id': rid, 'why': 'EN/ZH part missing', 'note_en': en, 'note_zh': zh}); stats['left'] += 1
        continue
    stats['written'] += 1; stats['kind: ' + kind] += 1
    diff.append({'ruler_id': rid, 'kind': kind, 'class': t.why, 'old_en': en, 'old_zh': zh, 'note_en': rem_en, 'note_zh': rem_zh,
                 'source_note_en': src_en, 'source_note_zh': src_zh})
    put('data/rulers.csv', r, 'note', rem_en, rem_zh, REASON_R)
    put('data/rulers.csv', r, 'source_note', src_en, src_zh, REASON_R)

# ---------------------------------------------------------------- D7: the other displayed texts
CODES = lambda v: bool(v) and bool(M.APPX_RX.search(v) or M.VOCAB_ID_RX.search(v) or M.FIELD_RX.search(v) or '(§)' in v or '（§）' in v)
cdiff = []
for path, bases in DISPLAY_TEXT.items():
    if path == 'data/rulers.csv': continue
    name = path[:-4].replace('data/', '') if path.startswith('data/') else path[:-4]
    for r in d.t.get(name, []):
        for b in bases:
            new = {}
            for lang in ('en', 'zh'):
                v = r.get(f'{b}_{lang}', '')
                if CODES(v):
                    o = M.clear_codes(v, lang == 'zh')
                    if o != v:
                        new[lang] = o
                        cdiff.append({'table': path, 'id': display_key(path, r), 'column': f'{b}_{lang}', 'before': v, 'after': o})
            if not new: continue
            stats[f'codes: {path}'] += len(new)
            if path.startswith('vocab/'):
                for lang, val in new.items():
                    d._note('set_term', f"{name}.{r.get('id', r.get('value', ''))}", f"{path} {b}_{lang} was: {r[f'{b}_{lang}']}. {REASON_C}", '')
                    r[f'{b}_{lang}'] = val
                d._touch(name)
            else:
                put(path, r, b, new.get('en', r[f'{b}_en']), new.get('zh', r[f'{b}_zh']), REASON_C)

print(f'{SES}: M1g-4 ruler-note split and Appendix A / ID clean-up')
for k, v in sorted(stats.items()):
    print(f'  {k:45} {v:7,}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(diff[0]), lineterminator='\n'); w.writeheader(); w.writerows(diff)
    with open(DIFF.replace('.csv', '-codes.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(cdiff[0]), lineterminator='\n'); w.writeheader(); w.writerows(cdiff)
if LEFT:
    with open(LEFT, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['ruler_id', 'why', 'note_en', 'note_zh'], lineterminator='\n'); w.writeheader(); w.writerows(left)
AP = 'docs/accepted-warnings.csv'
with open(AP, encoding='utf-8', newline='') as f:
    acc = list(csv.DictReader(f))
have = {(a['check'], a['id'], a['match']) for a in acc}
add = [{'check': 'V48', 'id': i, 'match': c, 'reason': why, 'session': SES} for i, c, why in HAND.FALSE if ('V48', i, c) not in have]
print(f'  V48 accepted rows added: {len(add)}')
if not DRY:
    with open(AP, 'w', encoding='utf-8', newline='') as f:      # first: the save-time guard reads the accepted rows
        w = csv.DictWriter(f, fieldnames=['check', 'id', 'match', 'reason', 'session'], lineterminator='\n')
        w.writeheader(); w.writerows(acc + add)
    d.save()
