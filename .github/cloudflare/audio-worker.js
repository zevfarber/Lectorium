// Lectorium audio service (2026-12-02): serves the recorded clips from Cloudflare R2 storage.
// A clip not yet in storage is fetched once from the repository and kept; a stored clip is compared
// with the repository's copy at most every six hours, so a re-recorded clip replaces the old one.
// Binding: AUDIO (R2 bucket "lectorium-audio"). No secrets.
const ORIGIN = 'https://raw.githubusercontent.com/zevfarber/Lectorium/main/';
const KEY_RE = /^audio\/[A-Za-z0-9._-]+\/(w\/)?\d+\.mp3$/;
const RECHECK_SECONDS = 6 * 3600;
const CORS = { 'access-control-allow-origin': '*', 'access-control-allow-methods': 'GET, HEAD, OPTIONS', 'access-control-allow-headers': 'range' };

async function fill(env, key, prevEtag) {
  const h = prevEtag ? { 'if-none-match': prevEtag } : {};
  const r = await fetch(ORIGIN + key, { headers: h, cf: { cacheTtl: 0 } });
  if (r.status === 304) return 'same';
  if (!r.ok) return r.status === 404 ? 'missing' : 'error';
  const buf = await r.arrayBuffer();
  if (!buf.byteLength) return 'error';
  await env.AUDIO.put(key, buf, { httpMetadata: { contentType: 'audio/mpeg' }, customMetadata: { oetag: r.headers.get('etag') || '' } });
  return 'stored';
}

async function recheck(env, key, prevEtag, marker) {
  try {
    const res = await fill(env, key, prevEtag);
    if (res === 'error') return;
    await caches.default.put(marker, new Response('ok', { headers: { 'cache-control': 'max-age=' + RECHECK_SECONDS } }));
  } catch (e) {}
}

export default {
  async fetch(req, env, ctx) {
    if (req.method === 'OPTIONS') return new Response(null, { headers: CORS });
    if (req.method !== 'GET' && req.method !== 'HEAD') return new Response('Method not allowed', { status: 405, headers: CORS });
    let key;
    try { key = decodeURIComponent(new URL(req.url).pathname.slice(1)); } catch (e) { key = ''; }
    if (!KEY_RE.test(key)) return new Response('Not found', { status: 404, headers: CORS });

    let head = await env.AUDIO.head(key);
    if (!head) {
      const res = await fill(env, key, null);
      if (res !== 'stored') return new Response(res === 'missing' ? 'Not found' : 'Unavailable', { status: res === 'missing' ? 404 : 502, headers: CORS });
      head = await env.AUDIO.head(key);
      if (!head) return new Response('Unavailable', { status: 502, headers: CORS });
    } else {
      const marker = new Request('https://recheck.lectorium.invalid/' + key);
      if (!(await caches.default.match(marker))) ctx.waitUntil(recheck(env, key, (head.customMetadata || {}).oetag || '', marker));
    }

    const h = new Headers(CORS);
    h.set('content-type', 'audio/mpeg');
    h.set('accept-ranges', 'bytes');
    h.set('etag', head.httpEtag);
    h.set('cache-control', 'public, max-age=3600');
    const inm = req.headers.get('if-none-match');
    if (inm && inm === head.httpEtag) return new Response(null, { status: 304, headers: h });

    const size = head.size;
    let start = 0, end = size - 1, partial = false;
    const m = /^bytes=(\d*)-(\d*)$/.exec(req.headers.get('range') || '');
    if (m && (m[1] || m[2])) {
      if (m[1]) { start = parseInt(m[1], 10); if (m[2]) end = Math.min(parseInt(m[2], 10), size - 1); }
      else { start = Math.max(0, size - parseInt(m[2], 10)); }
      if (start > end || start >= size) { h.set('content-range', 'bytes */' + size); return new Response(null, { status: 416, headers: h }); }
      partial = true;
    }
    const len = end - start + 1;
    h.set('content-length', String(len));
    if (partial) h.set('content-range', 'bytes ' + start + '-' + end + '/' + size);
    if (req.method === 'HEAD') return new Response(null, { status: partial ? 206 : 200, headers: h });
    const obj = await env.AUDIO.get(key, partial ? { range: { offset: start, length: len } } : undefined);
    if (!obj) return new Response('Unavailable', { status: 502, headers: CORS });
    return new Response(obj.body, { status: partial ? 206 : 200, headers: h });
  }
};
