"""Preview the website locally (Stage 4, S386). Standard library only.

Usage (from the repo root, after `python scripts/build.py`):
    python scripts/serve_site.py            # then open http://localhost:8000
    python scripts/serve_site.py --port 8080
    python scripts/serve_site.py --phone    # also reachable from a phone on the same Wi-Fi (S386b)

--phone listens on the local network instead of this computer only, and prints the address to open on the phone.
Windows may ask once whether Python may use the network: allow it on *private* networks only. Stop with Ctrl+C;
nothing stays open afterwards.

Every file is sent with `Cache-Control: no-store` (S556), so a reload always shows the files as they are now.

Serves `site/` and maps `/data/` to `../build/data/` and `/media/` to `../build/media/` (the folders build.py and
fetch_media.py write to), so nothing generated is copied into the repository; `/geo/` to `geo/` (map geometry, S524).
"""
import argparse, functools, http.server, os, socket, webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SITE = os.path.join(REPO, 'site')
BUILD = os.path.join(os.path.dirname(REPO), 'build')

class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        p = path.split('?', 1)[0].split('#', 1)[0]
        for prefix, root in (('/data/', os.path.join(BUILD, 'data')), ('/media/', os.path.join(BUILD, 'media')),
                             ('/geo/', os.path.join(REPO, 'geo'))):                   # S524: map geometry (Stage 5)
            if p.startswith(prefix):
                rel = http.server.SimpleHTTPRequestHandler.translate_path(self, '/' + p[len(prefix):])
                return os.path.join(root, os.path.relpath(rel, self.directory))
        return super().translate_path(path)
    def end_headers(self):
        # S556: the browser must not keep a preview's files. Without this it reuses a script it fetched days ago (it guesses
        # from the file's age how long a copy stays good) beside a stylesheet changed today: the old page in the new styles.
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()
    def log_message(self, *a):
        pass

def lan_ip():
    # the address this computer uses on the local network (no packet is sent)
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('192.168.0.1', 1))
        return s.getsockname()[0]
    except OSError:
        return None
    finally:
        s.close()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--port', type=int, default=8000)
    ap.add_argument('--phone', action='store_true', help='also serve to devices on the same Wi-Fi')
    a = ap.parse_args()
    if not os.path.exists(os.path.join(BUILD, 'data', 'index.json')):
        raise SystemExit('No build found: run  python scripts/build.py  first.')
    srv = http.server.ThreadingHTTPServer(('0.0.0.0' if a.phone else '127.0.0.1', a.port), functools.partial(Handler, directory=SITE))
    url = f'http://localhost:{a.port}/'
    print(f'Serving {SITE} at {url}  (data from {BUILD}); Ctrl+C to stop')
    if a.phone:
        ip = lan_ip()
        print(f'On your phone (same Wi-Fi), open:  http://{ip}:{a.port}/' if ip else 'Could not find this computer\'s network address; run  ipconfig  and use its IPv4 address.')
    webbrowser.open(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass

if __name__ == '__main__':
    main()
