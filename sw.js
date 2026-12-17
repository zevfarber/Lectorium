// Lectorium: lets the site install on a phone. Always asks the network first, so readers
// get new texts and fixes at once; a saved copy of the page and texts is used only offline.
// Audio is never stored here (too large).
const CACHE = 'lectorium-v1';
self.addEventListener('install', e => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
// A saved copy is marked (2026-12-17), so the page can tell the reader it is not seeing the live site:
// a reader whose network could not reach lectorium.guide (a certificate error from an antivirus or a
// filter) used to see an old library silently for days.
function markSaved(r){
  if (!r) return r;
  const h = new Headers(r.headers);
  h.set('X-Lectorium-Saved', r.headers.get('last-modified') || r.headers.get('date') || 'unknown');
  return new Response(r.body, { status: r.status, statusText: r.statusText, headers: h });
}
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;
  if (url.pathname.includes('/audio/') || /\.(mp3|wav|ogg)$/.test(url.pathname)) return;
  e.respondWith(
    fetch(req).then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)).catch(() => {}); }
      return res;
    }).catch(() => caches.match(req).then(r => r || caches.match('./')).then(markSaved))
  );
});
