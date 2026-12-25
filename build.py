"""Writes sw.js with a fresh version, so installed copies update. Run after any change: python3 build.py"""
import hashlib, json, pathlib
root = pathlib.Path(__file__).parent
skip = {"sw.js", "build.py", "README.md", ".nojekyll"}
files = sorted(p.relative_to(root).as_posix() for p in root.rglob("*")
               if p.is_file() and p.name not in skip and ".git" not in p.parts)
digest = hashlib.sha256(b"".join((root / f).read_bytes() for f in files)).hexdigest()[:12]
(root / "sw.js").write_text(f"""// Written by build.py. Keeps the whole app on the device so it opens without internet.
const CACHE = 'say-it-{digest}';
const FILES = {json.dumps(['./'] + files, indent=1)};
self.addEventListener('install', e => e.waitUntil(
  caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, {{ cache: 'reload' }})))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('say-it-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {{
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(caches.open(CACHE).then(c => c.match(e.request, {{ ignoreSearch: true }})).then(r => r || fetch(e.request)));
}});
""")
print(digest, len(files), "files")
