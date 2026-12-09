"""The change log in parts (schema v1.22, S449; S448 D4 a, S449 D1–D3 a).

`changes/log-1-stages0-3.csv` (S12–S385) and `changes/log-2-stage4-m1g.csv` (S386–S448) are frozen;
the last part in name order is the live one, to which `edit_ops` appends. Readers take every part in order.
An old checkout with a single `changes/log.csv` is still read. A new live part is started by a session's
script with `new_part(repo, name)` when the validator (V51) warns that a part passed 80 MB.
"""
import csv, glob, os, re

COLS = ['session', 'seq', 'op', 'ids', 'detail', 'source']
LIMIT_MB = 80                      # V51 warns above this (GitHub refuses files over 100 MB)

def _key(p):
    m = re.match(r'log-(\d+)', os.path.basename(p))
    return int(m.group(1)) if m else 0

def parts(repo='.'):
    """Every log file, oldest first (the single legacy log.csv if the repository has not been split)."""
    ps = sorted(glob.glob(os.path.join(repo, 'changes', 'log-*.csv')), key=_key)
    if ps:
        return ps
    legacy = os.path.join(repo, 'changes', 'log.csv')
    return [legacy] if os.path.exists(legacy) else []

def live_part(repo='.'):
    ps = parts(repo)
    return ps[-1] if ps else os.path.join(repo, 'changes', 'log-1.csv')

def read_part(path):
    with open(path, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))

def read_all(repo='.'):
    rows = []
    for p in parts(repo):
        rows += read_part(p)
    return rows

def write_part(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator='\n')
        w.writeheader(); w.writerows(rows)

def new_part(repo, name):
    """Start a new, empty live part (e.g. 'log-4-m1h.csv'); earlier parts become frozen."""
    if not re.match(r'log-\d+(-[a-z0-9-]+)?\.csv$', name) or _key(name) <= max(map(_key, parts(repo)), default=0):
        raise ValueError(f'{name}: the new part needs a higher number than {parts(repo)[-1:]}')
    write_part(os.path.join(repo, 'changes', name), [])
    return os.path.join(repo, 'changes', name)
