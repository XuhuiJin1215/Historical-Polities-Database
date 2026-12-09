"""S449 (Stage M1g-5), step 1: split changes/log.csv into parts (S448 D4 a; S449 plan D1–D3 a).

  log-1-stages0-3.csv   S12–S385  (Stages 0–3; frozen at the Stage-3 release)
  log-2-stage4-m1g.csv  S386–S448 (Stage 4 and M1 to M1g-4; frozen)
  log-3.csv             live part from S449 (edit_ops appends here)

Checks: rows in session order; the parts joined, re-written with the standard writer, equal the old file
byte for byte. Run from repo/:  python changes/S449_log_split.py
"""
import io, os, re, sys
sys.path.insert(0, 'scripts')
import changelog

OLD = 'changes/log.csv'
CUTS = [('log-1-stages0-3.csv', 12, 385), ('log-2-stage4-m1g.csv', 386, 448)]
LIVE = 'log-3.csv'

def num(s):
    return int(re.match(r'S(\d+)', s).group(1))

def main():
    if not os.path.exists(OLD):
        print('nothing to do: changes/log.csv is already split'); return
    raw = open(OLD, encoding='utf-8', newline='').read()
    rows = changelog.read_part(OLD)
    seq = [num(r['session']) for r in rows]
    assert all(b >= a for a, b in zip(seq, seq[1:])), 'log not in session order'
    assert seq[-1] <= CUTS[-1][2], f'log has rows after S{CUTS[-1][2]}'
    joined = []
    for name, lo, hi in CUTS:
        part = [r for r in rows if lo <= num(r['session']) <= hi]
        changelog.write_part(os.path.join('changes', name), part)
        joined += part
        print(f'  wrote changes/{name}: {len(part)} rows, {os.path.getsize(os.path.join("changes", name)) / 1e6:.1f} MB')
    assert len(joined) == len(rows)
    buf = io.StringIO()
    import csv
    w = csv.DictWriter(buf, fieldnames=changelog.COLS, lineterminator='\n'); w.writeheader(); w.writerows(joined)
    assert buf.getvalue() == raw, 'joined parts differ from the old file'
    changelog.write_part(os.path.join('changes', LIVE), [])
    os.remove(OLD)
    print(f'  wrote changes/{LIVE} (empty, live); removed {OLD}; joined parts equal the old file byte for byte')

if __name__ == '__main__':
    main()
