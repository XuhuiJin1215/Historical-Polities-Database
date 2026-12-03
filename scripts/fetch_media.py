"""Fetch licence metadata and images for the flags (schema v1.9 §2.19, standards v1.32 §7c).

Run on a computer with internet access, from the repo root, after a batch has added flag rows:
    python scripts/fetch_media.py                 # new files: metadata into data/media.csv, images into ../build/media/
    python scripts/fetch_media.py --recheck       # yearly: re-query every file, report licence or image changes
    python scripts/fetch_media.py --no-download   # metadata only
Options: --out DIR (default ../build/media, outside repo/), --width 320 (PNG rendering width), --pause 0.5 (seconds
between downloads), --fixtures FILE (offline test with recorded API data; no network).
Then run  python scripts/validate.py  (V37 warns about files still without metadata; V38 rejects non-free licences).

Standard library only. It asks the Wikimedia Commons API for up to 50 files per request, with a descriptive User-Agent
(Wikimedia's policy for automated clients) and no personal data. Images are saved as PNG/JPEG renderings at a fixed width,
never hotlinked. data/media.csv is written by this script; edit it by hand only to correct metadata.
"""
import argparse, base64, csv, datetime, hashlib, html, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate import SPEC

API = 'https://commons.wikimedia.org/w/api.php'
USER_AGENT = ('HistoricalPolitiesDatabase/1.0 (https://github.com/XuhuiJin1215/Historical-Polities-Database; '
              'non-commercial history database) python-urllib')
COLS = [c for c, _ in SPEC['data/media.csv']]
EXT = {'image/svg+xml': 'png', 'image/png': 'png', 'image/jpeg': 'jpg', 'image/gif': 'gif', 'image/tiff': 'jpg',
       'image/webp': 'png'}


def media_filename(commons_file, mime):
    """Local file name of the rendering: ASCII-safe, unique (hash of the Commons name), extension of the rendering."""
    base = re.sub(r'[^A-Za-z0-9._-]+', '_', commons_file).strip('_')[:80]
    h = hashlib.md5(commons_file.encode('utf-8')).hexdigest()[:8]
    return f'{base}-{h}.{EXT.get(mime, "png")}'


def commons_url(commons_file):
    return 'https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(commons_file.replace(' ', '_'))


def classify(code, short):
    """Licence class from extmetadata License (machine code) and LicenseShortName."""
    c, sh = (code or '').lower(), (short or '').lower()
    if c.startswith('cc0') or 'cc0' in sh:
        return 'cc0'
    if c.startswith('pd') or 'public domain' in sh:
        return 'public_domain'
    if '-nc' in c or '-nd' in c or ' nc' in sh or ' nd' in sh or '-nc' in sh or '-nd' in sh:
        return 'other'
    if c.startswith('cc-by-sa') or sh.startswith('cc by-sa') or sh.startswith('cc-by-sa'):
        return 'cc_by_sa'
    if c.startswith('cc-by') or sh.startswith('cc by') or sh.startswith('cc-by'):
        return 'cc_by'
    if c == 'attribution' or sh == 'attribution':      # Commons {{Attribution}}: any use with credit = CC BY (standards v1.55 §7c D5, S235a)
        return 'cc_by'
    return 'other'


def plain(v, limit=300):
    """HTML from the file page -> plain text."""
    t = html.unescape(re.sub(r'<[^>]+>', ' ', v or ''))
    t = re.sub(r'\s+', ' ', t).strip()
    return t[:limit].rstrip() + ('…' if len(t) > limit else '')


class Commons:
    def __init__(self, fixtures=None, width=320):
        self.width = width
        self.fx = None
        if fixtures:
            with open(fixtures, encoding='utf-8') as f:
                self.fx = json.load(f)

    def _get(self, url, binary=False, tries=3):
        req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT, 'Accept-Encoding': 'identity'})
        for k in range(tries):
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    data = r.read()
                return data if binary else json.loads(data.decode('utf-8'))
            except urllib.error.HTTPError as e:
                if e.code in (429, 503) and k < tries - 1:
                    wait = int(e.headers.get('Retry-After', '5') or 5)
                    print(f'    server busy ({e.code}); waiting {wait} s')
                    time.sleep(min(wait, 60)); continue
                raise
            except urllib.error.URLError:
                if k < tries - 1:
                    time.sleep(3); continue
                raise

    def query(self, files):
        """{requested name: page dict or None}, {requested name: new name} for renamed files."""
        titles = ['File:' + f for f in files]
        if self.fx is not None:                      # offline: assemble the reply from recorded pages, as the API would
            redirects = [{'from': t, 'to': self.fx.get('redirects', {}).get(t)} for t in titles
                         if t in self.fx.get('redirects', {})]
            final = {t: self.fx.get('redirects', {}).get(t, t) for t in titles}
            pages = [self.fx['pages'].get(final[t], {'title': final[t], 'missing': True}) for t in titles]
            data = {'query': {'redirects': redirects, 'pages': pages}}
        else:
            params = {'action': 'query', 'format': 'json', 'formatversion': '2', 'prop': 'imageinfo', 'redirects': '1',
                      'iiprop': 'url|size|sha1|mime|extmetadata', 'iiurlwidth': str(self.width), 'maxlag': '5',
                      'iiextmetadatafilter': 'License|LicenseShortName|LicenseUrl|Artist|Credit|AttributionRequired',
                      'titles': '|'.join(titles)}
            data = self._get(API + '?' + urllib.parse.urlencode(params))
            if 'error' in data:
                raise RuntimeError(f'Commons API error: {data["error"]}')
        q = data.get('query', {})
        norm = {n['from']: n['to'] for n in q.get('normalized', [])}
        redir = {r['from']: r['to'] for r in q.get('redirects', [])}
        by_title = {p['title']: p for p in q.get('pages', [])}
        out, renamed = {}, {}
        for f, t in zip(files, titles):
            t1 = norm.get(t, t)
            t2 = redir.get(t1, t1)
            if t2 != t1:
                renamed[f] = t2[5:]
            p = by_title.get(t2)
            out[f] = None if (p is None or p.get('missing') or not p.get('imageinfo')) else p
        return out, renamed

    def download(self, url):
        if self.fx is not None:
            v = self.fx.get('images', {}).get(url)      # base64 in the fixture file
            return base64.b64decode(v) if v else None
        return self._get(url, binary=True)


def row_from(f, page, today):
    ii = page['imageinfo'][0]
    em = {k: (v.get('value') if isinstance(v, dict) else v) for k, v in (ii.get('extmetadata') or {}).items()}
    lic = classify(em.get('License'), em.get('LicenseShortName'))
    req = str(em.get('AttributionRequired', '')).lower() == 'true' and lic not in ('public_domain', 'cc0')
    return {'commons_file': f, 'licence': lic, 'licence_name': plain(em.get('LicenseShortName'), 80),
            'licence_url': plain(em.get('LicenseUrl'), 200), 'author': plain(em.get('Artist')), 'credit': plain(em.get('Credit')),
            'attribution_required': 'true' if req else 'false', 'sha1': ii.get('sha1', ''), 'width': str(ii.get('width', '')),
            'height': str(ii.get('height', '')), 'mime': ii.get('mime', ''), 'retrieved': today}, ii.get('thumburl') or ii.get('url')


def main():
    if hasattr(sys.stdout, 'reconfigure'):          # Windows consoles: never fail on a character they cannot show
        sys.stdout.reconfigure(errors='replace')
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default='.')
    ap.add_argument('--out', default=None, help='image folder (default ../build/media, outside repo/)')
    ap.add_argument('--width', type=int, default=320)
    ap.add_argument('--pause', type=float, default=0.5)
    ap.add_argument('--recheck', action='store_true')
    ap.add_argument('--no-download', action='store_true')
    ap.add_argument('--fixtures', default=None)
    a = ap.parse_args()
    repo = os.path.abspath(a.repo)
    out = os.path.abspath(a.out) if a.out else os.path.join(os.path.dirname(repo), 'build', 'media')
    today = datetime.date.today().isoformat()

    with open(os.path.join(repo, 'data/flags.csv'), encoding='utf-8', newline='') as fh:
        wanted = list(dict.fromkeys(r['commons_file'] for r in csv.DictReader(fh) if r['commons_file']))
    mpath = os.path.join(repo, 'data/media.csv')
    with open(mpath, encoding='utf-8', newline='') as fh:
        media = {r['commons_file']: r for r in csv.DictReader(fh)}
    targets = wanted if a.recheck else [f for f in wanted if f not in media or media[f]['licence'] == 'other']   # 'other' re-asked (S235a)
    print(f'{len(wanted)} flag images in data/flags.csv; {len(media)} with metadata; querying {len(targets)}')

    api = Commons(a.fixtures, a.width)
    missing, renamed, nonfree, changed, thumbs = [], {}, [], [], {}
    for k in range(0, len(targets), 50):
        chunk = targets[k:k + 50]
        pages, ren = api.query(chunk)
        renamed.update(ren)
        for f in chunk:
            if pages[f] is None:
                missing.append(f); continue
            row, thumb = row_from(f, pages[f], today)
            old = media.get(f)
            if old and (old['sha1'] != row['sha1'] or old['licence'] != row['licence']):
                changed.append(f'{f}: licence {old["licence"]} -> {row["licence"]}, sha1 {old["sha1"][:8]} -> {row["sha1"][:8]}')
            if row['licence'] == 'other':
                nonfree.append(f'{f} ({row["licence_name"] or "no licence stated"})')
            media[f] = row
            thumbs[f] = (thumb, old is None or (old and old['sha1'] != row['sha1']))
        if k + 50 < len(targets):
            time.sleep(a.pause)

    rows = sorted(media.values(), key=lambda r: r['commons_file'])
    with open(mpath, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=COLS, lineterminator='\n', extrasaction='ignore')
        w.writeheader(); w.writerows(rows)
    print(f'  wrote data/media.csv ({len(rows)} rows)')

    got = 0
    if not a.no_download:
        os.makedirs(out, exist_ok=True)
        for f in wanted:
            r = media.get(f)
            if not r or r['licence'] == 'other':
                continue
            path = os.path.join(out, media_filename(f, r['mime']))
            thumb, refresh = thumbs.get(f, (None, False))
            if os.path.exists(path) and not refresh:
                continue
            if thumb is None:                         # metadata from an earlier run: ask again for the rendering URL
                pages, _ = api.query([f]); thumb = pages[f] and row_from(f, pages[f], today)[1]
            data = thumb and api.download(thumb)
            if not data:
                missing.append(f'{f} (image download failed)'); continue
            with open(path, 'wb') as fh:
                fh.write(data)
            got += 1
            time.sleep(a.pause)
        print(f'  downloaded {got} image(s) to {out}')

    for title, items in (('Not found on Commons (check the file name in data/flags.csv)', missing),
                         ('Renamed on Commons (update data/flags.csv with set_flag)', [f'{f} -> {t}' for f, t in renamed.items()]),
                         ('Not under a free licence (choose another file; V38)', nonfree),
                         ('Changed since the last check (review)', changed)):
        if items:
            print(f'\n{title}:')
            for x in items:
                print('  - ' + x)
    print('\nNext: python scripts/validate.py')


if __name__ == '__main__':
    main()
