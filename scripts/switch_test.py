"""Test a change script's switches without running every combination (workflow W11, S196, Xuhui, 2026-11-17).

A change script reads its switches from environment variables <PREFIX>_<KEY> = 'a' | 'b' (e.g. S196_D1). Instead of all
2^n combinations, this runs:
  1. all a, and each switch alone on b (n + 1 runs);
  2. all b;
  3. every pair of switches whose single-b runs changed rows about a common polity (their "footprints" overlap).
Footprint of a switch: the polities named (by label, so shifted IDs do not matter) in the rows of data/*.csv that differ between
its single-b run and the all-a run. Shared neighbours (an overlord, a conqueror) count, so the test errs on the side of more pairs.
Every run starts from a fresh copy of the repo, runs the change script, then validate.py; any error or crash fails the test.

Usage (from the repo root, before the change script has been applied):
  python scripts/switch_test.py changes/S197_G06_B13.py --prefix S197 --keys D1,D2,D3 [--jobs 2] [--full]
--full runs every combination instead (2^n runs); use it only for small n or on request.
"""
import argparse, collections, concurrent.futures as cf, csv, itertools, os, re, shutil, subprocess, sys, tempfile

ID_COLS = {'ruler_id', 'exclusion_id', 'admin_id'}          # generated IDs: dropped before comparing
PID = re.compile(r'\bP\d{5}(?:-\d{2})?\b')
EID = re.compile(r'\bE\d{5}\b')


def run_one(repo, script, prefix, keys, combo, keep):
    tmp = tempfile.mkdtemp(prefix='swt_')
    dst = os.path.join(tmp, 'repo')
    shutil.copytree(repo, dst, ignore=shutil.ignore_patterns('workbook', '__pycache__', '.git'))
    env = dict(os.environ, **{f'{prefix}_{k}': v for k, v in zip(keys, combo)})
    r = subprocess.run([sys.executable, script], cwd=dst, env=env, capture_output=True, text=True)
    if r.returncode != 0:
        out = 'SCRIPT FAILED: ' + ' | '.join((r.stdout + r.stderr).strip().splitlines()[-3:])
        errors, warnings = None, None
    else:
        v = subprocess.run([sys.executable, 'scripts/validate.py'], cwd=dst, capture_output=True, text=True)
        out = (v.stdout.strip().splitlines() or ['?'])[-1]
        m = re.search(r'(\d+) errors?, (\d+) warnings?', out)
        errors, warnings = (int(m.group(1)), int(m.group(2))) if m else (None, None)
    rows = footprint_rows(dst) if keep and errors == 0 else None
    shutil.rmtree(tmp, ignore_errors=True)
    return ''.join(combo), errors, warnings, out, rows


def footprint_rows(repo):
    """Every data row with generated IDs removed and polity/phase/event IDs replaced by labels; returns
    {table: Counter(normalised row -> count)} and, per normalised row, the polity labels it names."""
    d = os.path.join(repo, 'data')
    load = lambda t: list(csv.DictReader(open(os.path.join(d, t + '.csv'), encoding='utf-8')))
    lab = {r['polity_id']: r['name_en'] + (f' ({r["qualifier_en"]})' if r['qualifier_en'] else '') for r in load('polities')}
    ev = {r['event_id']: r['name_en'] + ' ' + r['start'] for r in load('events')}
    out = {}
    for f in sorted(os.listdir(d)):
        if not f.endswith('.csv'):
            continue
        t = f[:-4]
        cnt = collections.Counter()
        for r in load(t):
            names = set()
            def sub_p(m):
                pid = m.group(0)[:6]
                names.add(lab.get(pid, pid))
                return lab.get(pid, pid) + ('#' if '-' in m.group(0) else '')
            vals = []
            for k, v in r.items():
                if k in ID_COLS or (t == 'events' and k == 'event_id'):
                    continue
                v = PID.sub(sub_p, v or '')
                v = EID.sub(lambda m: ev.get(m.group(0), m.group(0)), v)
                vals.append(v)
            cnt[(tuple(vals), frozenset(names))] += 1
        out[t] = cnt
    return out


def footprint(base, other):
    names = set()
    for t in base:
        diff = (base[t] - other.get(t, collections.Counter())) + (other.get(t, collections.Counter()) - base[t])
        for (_, ns) in diff:
            names |= ns
    return names


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('script'); ap.add_argument('--prefix', required=True); ap.add_argument('--keys', required=True)
    ap.add_argument('--repo', default='.'); ap.add_argument('--jobs', type=int, default=2); ap.add_argument('--full', action='store_true')
    a = ap.parse_args()
    keys = a.keys.split(',')
    n = len(keys)
    results = {}
    def batch(combos, keep=False):
        with cf.ProcessPoolExecutor(a.jobs) as ex:
            futs = [ex.submit(run_one, os.path.abspath(a.repo), a.script, a.prefix, keys, c, keep) for c in combos]
            for fu in cf.as_completed(futs):
                c, e, w, out, rows = fu.result()
                results[c] = (e, w, out, rows)
                print(f'  {c}  {out}', flush=True)
    if a.full:
        print(f'Full test: {2 ** n} combinations')
        batch([tuple(t) for t in itertools.product('ab', repeat=n)])
    else:
        singles = [tuple('a' * n)] + [tuple('b' if j == i else 'a' for j in range(n)) for i in range(n)]
        print(f'Stage 1: all a and each switch alone ({len(singles)} runs)')
        batch(singles, keep=True)
        base = results['a' * n][3]
        fps = {}
        for i, k in enumerate(keys):
            c = ''.join('b' if j == i else 'a' for j in range(n))
            fps[k] = footprint(base, results[c][3]) if base is not None and results[c][3] is not None else None
            print(f'  footprint {k}: ' + ('(not computed: run failed)' if fps[k] is None else (', '.join(sorted(fps[k])) or '(no data change)')))
        pairs = [(i, j) for i, j in itertools.combinations(range(n), 2)
                 if fps[keys[i]] is None or fps[keys[j]] is None or fps[keys[i]] & fps[keys[j]]]
        rest = [tuple('b' * n)] + [tuple('b' if x in (i, j) else 'a' for x in range(n)) for i, j in pairs]
        rest = [c for c in dict.fromkeys(rest) if ''.join(c) not in results]
        print(f'Stage 2: all b and {len(pairs)} overlapping pairs ({len(rest)} runs): '
              + ', '.join(f'{keys[i]}+{keys[j]}' for i, j in pairs))
        batch(rest)
    bad = {c: v for c, v in results.items() if v[0] != 0}
    ws = [v[1] for v in results.values() if v[1] is not None]
    print(f'\nSwitch test: {len(results)} runs (of {2 ** n} combinations); '
          + ('0 errors in every run' if not bad else f'{len(bad)} runs with errors: ' + ', '.join(sorted(bad)))
          + (f'; warnings {min(ws)}–{max(ws)}' if ws else ''))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
