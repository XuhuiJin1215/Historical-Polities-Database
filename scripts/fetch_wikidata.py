"""Fetch Wikidata QIDs (and coordinates of places) for polities and vocabulary terms (schema v1.11; S83 D7).

Run on a computer with internet access, from the repo root, after a batch has been applied:
    python scripts/fetch_wikidata.py              # polities with an enwiki title but no wikidata + open requests
    python scripts/fetch_wikidata.py --dry-run    # show what would change, write nothing
A request's `enwiki` value may be 'zh:<Chinese Wikipedia title>', and may list fallbacks separated by ' || ' (S87a); a fallback starting with '~' gives coordinates only (S87b). Options: --requests FILE (default ../notes/fetch/wikidata-requests.csv), --force (overwrite a different QID or coordinates
already stored), --fixtures FILE (offline test with recorded API data; no network), --pause 0.5.
Then run  python scripts/validate.py  (V43 checks the format and warns about places with a QID but no coordinates).

What it asks: first the Wikipedia API (action=query, redirects) to resolve each title to its article (S127, W5: wbgetentities
alone missed many redirects, which came back as not_found and needed a follow-up session); then the Wikidata API
(wbgetentities) for the item linked to each resolved article, up to 50 titles per request; for places also the coordinate
location (P625). Redirects are handled so (S127):
  - to a whole article: for vocabulary requests the target's item is stored (status done, note "via redirect to …"), because a
    place or term redirect is another name of the same thing; for polities it is reported as `redirect`, not stored, because a
    polity title may redirect to a broader subject (e.g. a movement): the batch checks and sets enwiki to the target;
  - to a section of an article ("Title#Section"): never stored; reported as `redirect` with the target;
  - a disambiguation page: reported, not stored. Standard library only; a descriptive
User-Agent (Wikimedia's policy for automated clients) and no personal data.

What it writes: `wikidata` in data/polities.csv; `wikidata` (and `lat`, `lon` for places) in vocab/*.csv; the status of
each request (done / not_found / redirect / disambiguation / conflict) in the request list. CSVs keep their column order,
row order and LF line endings, so the export round trip stays byte-identical.
"""
import argparse, csv, json, os, sys, time, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate import SPEC

API = 'https://www.wikidata.org/w/api.php'
WP_API = {'enwiki': 'https://en.wikipedia.org/w/api.php', 'zhwiki': 'https://zh.wikipedia.org/w/api.php'}
USER_AGENT = ('HistoricalPolitiesDatabase/1.0 (https://github.com/XuhuiJin1215/Historical-Polities-Database; '
              'non-commercial history database) python-urllib')
VOCABS = ('places', 'languages', 'religions', 'ethnic_groups', 'ideologies')
DISAMBIGUATION = {'Q4167410'}          # instance of: Wikimedia disambiguation page
REQUEST_COLS = ['table', 'id', 'enwiki', 'session', 'status', 'note']


def coord(x):
    """4 decimals (about 10 m), written as the workbook export writes numbers (no trailing zeros), so the round trip
    export.py <-> make_workbook.py stays byte-identical."""
    f = round(float(x), 4)
    return str(int(f)) if f.is_integer() else repr(f)


def norm_title(t):
    """enwiki titles get a capital first letter; a request may instead name a Chinese Wikipedia article as 'zh:标题'
    (S87a: better for ancient Chinese sites), kept as written."""
    t = t.replace('_', ' ').strip()
    if t.startswith('zh:'):
        return 'zh:' + t[3:].strip()
    return t[:1].upper() + t[1:] if t else t


def site_of(t):
    return ('zhwiki', t[3:]) if t.startswith('zh:') else ('enwiki', t)


class Wikidata:
    def __init__(self, fixtures=None, pause=0.5):
        self.pause, self.fx = pause, None
        if fixtures:
            with open(fixtures, encoding='utf-8') as f:
                self.fx = json.load(f)        # {"<title1>|<title2>|...": <API JSON>, ...}

    def _get(self, params, tries=3, api=API, fx_prefix=''):
        key = fx_prefix + params['titles']
        if self.fx is not None:
            return self.fx.get(key, {'entities': {}} if not fx_prefix else {'query': {}})
        url = api + '?' + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
        for k in range(tries):
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    data = json.loads(r.read().decode('utf-8'))
                time.sleep(self.pause)
                return data
            except (urllib.error.URLError, TimeoutError) as e:
                if k == tries - 1:
                    raise SystemExit(f'Wikidata API not reachable: {e}')
                time.sleep(2 * (k + 1))

    def follow(self, titles):
        """S127 (W5): resolve titles through the Wikipedia API. Returns {title: (article, fragment)}; article == title when
        the title is already an article (or the API gives nothing, e.g. a missing page or offline fixtures without a 'wp:' entry)."""
        out = {}
        for site in ('enwiki', 'zhwiki'):
            prefix = 'zh:' if site == 'zhwiki' else ''
            group = [t for t in titles if site_of(t)[0] == site]
            for i in range(0, len(group), 50):
                chunk = group[i:i + 50]
                q = (self._get({'action': 'query', 'titles': '|'.join(site_of(t)[1] for t in chunk), 'redirects': '1',
                                'format': 'json', 'formatversion': '2'}, api=WP_API[site], fx_prefix='wp:') or {}).get('query') or {}
                step = {}
                for n in q.get('normalized') or []:
                    step[n['from']] = (n['to'], '')
                for r in q.get('redirects') or []:
                    step[r['from']] = (r['to'], r.get('tofragment', ''))
                for t in chunk:
                    cur, frag, seen = site_of(t)[1], '', set()
                    while cur in step and cur not in seen:       # normalisation, then redirect (and double redirects)
                        seen.add(cur)
                        cur, f = step[cur]
                        frag = f or frag
                    out[t] = (norm_title(prefix + cur), frag)
        return out

    def lookup(self, titles):
        """titles -> {title: (status, qid, lat, lon, note)}; redirects resolved first (S127), then Wikidata in batches,
        then one request per unresolved article."""
        titles = list(dict.fromkeys(norm_title(t) for t in titles if t))
        art = self.follow(titles)
        targets = list(dict.fromkeys(a for a, frag in art.values() if not frag))
        found = {}
        for site in ('enwiki', 'zhwiki'):
            group = [t for t in targets if site_of(t)[0] == site]
            for i in range(0, len(group), 50):
                found.update(self._resolve(group[i:i + 50]))
        for t in [t for t in targets if found.get(t, ('unresolved',))[0] == 'unresolved']:
            found.update(self._resolve([t], single=True))
        out = {}
        for t in titles:
            a, frag = art[t]
            if frag:
                out[t] = ('redirect', '', '', '', f'redirect to a section, "{a}#{frag}"; not stored: use an article title')
            elif a == t:
                out[t] = found[a]
            else:
                st, q, lat, lon, note = found[a]
                out[t] = (st, q, lat, lon, (note + '; ' if note else '') + f'via redirect to "{a}"') if st == 'done' else found[a]
        return out

    def _resolve(self, chunk, single=False):
        site = site_of(chunk[0])[0]
        prefix = 'zh:' if site == 'zhwiki' else ''
        data = self._get({'action': 'wbgetentities', 'sites': site, 'titles': '|'.join(site_of(t)[1] for t in chunk), 'redirects': 'yes',
                          'props': 'sitelinks|claims', 'sitefilter': site, 'format': 'json', 'formatversion': '2'})
        res, by_title = {}, {}
        for qid, ent in (data.get('entities') or {}).items():
            if 'missing' in ent:
                t = norm_title(prefix + ent.get('title', ''))
                if t:
                    res[t] = ('not_found', '', '', '', f'no Wikidata item linked to this {site} title')
                continue
            link = ((ent.get('sitelinks') or {}).get(site) or {})
            linked = norm_title(prefix + link.get('title', ''))
            claims = ent.get('claims') or {}
            inst = {c.get('mainsnak', {}).get('datavalue', {}).get('value', {}).get('id') for c in claims.get('P31', [])}
            lat = lon = ''
            for c in claims.get('P625', []):
                v = c.get('mainsnak', {}).get('datavalue', {}).get('value') or {}
                if 'latitude' in v and c.get('rank') != 'deprecated':
                    lat, lon = coord(v['latitude']), coord(v['longitude'])
                    if c.get('rank') == 'preferred':
                        break
            status = 'disambiguation' if inst & DISAMBIGUATION else 'done'
            by_title[linked] = (status, ent.get('id', qid), lat, lon,
                                'title is a disambiguation page' if status == 'disambiguation' else '')
        for t in chunk:
            if t in res:
                continue
            if t in by_title:
                res[t] = by_title[t]
            elif single and len(by_title) == 1:
                # the requested title was a redirect: the item belongs to the target article
                (target, v), = by_title.items()
                res[t] = ('redirect', v[1], v[2], v[3], f'redirect to "{target}" ({v[1]}); not stored: use the target title if it is the same subject')
            else:
                res[t] = ('unresolved', '', '', '', '')
        if single:
            for t in chunk:
                if res[t][0] == 'unresolved':
                    res[t] = ('not_found', '', '', '', 'not found (check the exact title, or add a fallback after " || ")')
        return res


def read(path):
    with open(path, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def write(path, rows, cols):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator='\n')
        w.writeheader(); w.writerows(rows)


def candidates(value):
    """A request may list fallback titles separated by ' || ' (S87a), e.g. 'zh:秦雍城遗址 || zh:雍城'.
    A title starting with '~' gives coordinates only (S87b): the point of a modern place standing in for an unlocated site;
    its item is not stored. Returns (title, approx) pairs."""
    out = []
    for t in value.split('||'):
        t = t.strip()
        if t:
            out.append((norm_title(t[1:]), True) if t.startswith('~') else (norm_title(t), False))
    return out


def pick(found, value):
    """First exact candidate with an item and coordinates, else the first exact one with an item, else the first '~'
    candidate with coordinates, else the first result. Returns (title, approx, result)."""
    res = [(t, ap, found[t]) for t, ap in candidates(value)]
    for test in (lambda ap, r: not ap and r[0] == 'done' and r[1] and r[2],
                 lambda ap, r: not ap and r[0] == 'done' and r[1],
                 lambda ap, r: ap and r[0] == 'done' and r[2]):
        for t, ap, r in res:
            if test(ap, r):
                return t, ap, r
    t, ap, r = res[0]
    return t, False, r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default='.')
    ap.add_argument('--requests', default=None)
    ap.add_argument('--force', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--fixtures', default=None)
    ap.add_argument('--pause', type=float, default=0.5)
    a = ap.parse_args()
    repo = a.repo
    req_path = a.requests or os.path.join(repo, '..', 'notes', 'fetch', 'wikidata-requests.csv')

    pol_path = os.path.join(repo, 'data', 'polities.csv')
    pol_cols = [c for c, _ in SPEC['data/polities.csv']]
    pols = read(pol_path)
    vocab = {v: read(os.path.join(repo, 'vocab', f'{v}.csv')) for v in VOCABS}
    vcols = {v: [c for c, _ in SPEC[f'vocab/{v}.csv']] for v in VOCABS}
    reqs = read(req_path) if os.path.exists(req_path) else []
    open_reqs = [r for r in reqs if r['status'] in ('', 'not_found') or a.force]

    todo_p = [p for p in pols if p['enwiki'] and (not p['wikidata'] or a.force)]
    titles = [p['enwiki'] for p in todo_p] + [t for r in open_reqs for t, _ in candidates(r['enwiki'])]
    if not titles:
        print('Nothing to fetch: no polity with an enwiki title but no wikidata, and no open requests.')
        return
    print(f'Querying Wikidata for {len(set(titles))} titles ({len(todo_p)} polities, {len(open_reqs)} vocabulary requests)…')
    found = Wikidata(a.fixtures, a.pause).lookup(titles)

    report, changed = [], {'polities': False, **{v: False for v in VOCABS}}
    for p in todo_p:
        st, q, _, _, note = found[norm_title(p['enwiki'])]
        if st == 'done' and 'via redirect to' in note:
            # S127: a polity title may redirect to a broader subject; the batch checks it and sets enwiki to the target
            report.append(f'redirect  {p["polity_id"]} {p["enwiki"]!r}: {note} ({q}); not stored: set enwiki to the target if it is this polity')
            continue
        if st == 'done' and q:
            if p['wikidata'] and p['wikidata'] != q and not a.force:
                report.append(f'conflict  {p["polity_id"]} {p["enwiki"]!r}: stored {p["wikidata"]}, Wikidata gives {q} (use --force to replace)')
                continue
            if p['wikidata'] != q:
                p['wikidata'] = q; changed['polities'] = True
                report.append(f'{st:<9} {p["polity_id"]} {p["enwiki"]!r} -> {q}' + (f'  ({note})' if note else ''))
        else:
            report.append(f'{st:<9} {p["polity_id"]} {p["enwiki"]!r}: {note}')
    for r in open_reqs:
        used, approx, (st, q, lat, lon, note) = pick(found, r['enwiki'])
        if len(candidates(r['enwiki'])) > 1 and st == 'done' and not approx:
            note = (note + '; ' if note else '') + f'matched {used}'
        rows = {t['id']: t for t in vocab.get(r['table'], [])}
        t = rows.get(r['id'])
        if t is None:
            r['status'], r['note'] = 'not_found', f'no term {r["id"]} in vocab/{r["table"]}.csv'
            report.append(f'not_found {r["table"]}/{r["id"]}: no such term'); continue
        if approx:
            if r['table'] != 'places':
                r['status'], r['note'] = 'not_found', "'~' (coordinates only) applies to places"
                report.append(f'not_found {r["id"]}: \'~\' applies to places only'); continue
            if t['lat'] and not a.force:
                r['status'], r['note'] = 'conflict', f'coordinates already set ({t["lat"]}, {t["lon"]})'
                report.append(f'conflict  {r["id"]}: coordinates already set (use --force to replace)'); continue
            t['lat'], t['lon'] = lat, lon; changed['places'] = True
            r['status'], r['note'] = 'approx', f'coordinates of {used} ({q}); item not stored'
            report.append(f'approx    {r["id"]} -> ({lat}, {lon}) from {used}')
            continue
        if st == 'done' and q:
            if t['wikidata'] and t['wikidata'] != q and not a.force:
                r['status'], r['note'] = 'conflict', f'stored {t["wikidata"]}, Wikidata gives {q}'
                report.append(f'conflict  {r["id"]} {r["enwiki"]!r}: stored {t["wikidata"]}, Wikidata gives {q}'); continue
            t['wikidata'] = q; changed[r['table']] = True
            if r['table'] == 'places':
                if lat and (not t['lat'] or a.force):
                    t['lat'], t['lon'] = lat, lon
                elif not lat:
                    alt = next(((u, found[u]) for u, ap in candidates(r['enwiki']) if ap and found[u][0] == 'done' and found[u][2]), None)
                    if alt and (not t['lat'] or a.force):
                        lat, lon = alt[1][2], alt[1][3]
                        t['lat'], t['lon'] = lat, lon
                        note = (note + '; ' if note else '') + f'item has no coordinates: point of {alt[0]} used (approximate)'
                    elif not t['lat']:
                        note = (note + '; ' if note else '') + 'no coordinates on Wikidata: enter lat/lon by hand'
            r['status'], r['note'] = st, note
            report.append(f'{st:<9} {r["id"]} {r["enwiki"]!r} -> {q}' + (f' ({lat}, {lon})' if r['table'] == 'places' and lat else '')
                          + (f'  ({note})' if note else ''))
        else:
            r['status'], r['note'] = st, note
            report.append(f'{st:<9} {r["id"]} {r["enwiki"]!r}: {note}')

    for line in report:
        print('  ' + line)
    n_ok = sum(1 for l in report if l.startswith(('done', 'approx')))
    print(f'{n_ok} stored, {len(report) - n_ok} to check.' + ('  (dry run: nothing written)' if a.dry_run else ''))
    if a.dry_run:
        return
    if changed['polities']:
        write(pol_path, pols, pol_cols)
    for v in VOCABS:
        if changed[v]:
            write(os.path.join(repo, 'vocab', f'{v}.csv'), vocab[v], vcols[v])
    if reqs:
        write(req_path, reqs, REQUEST_COLS)
    print('Next: python scripts/validate.py')


if __name__ == '__main__':
    main()
