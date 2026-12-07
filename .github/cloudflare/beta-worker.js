// Lectorium beta service: tutor relay, feedback/corrections, reading counts, and (2026-12-02) code levels.
// A code has a tier: beta (invited testers, everything), free (sign-up: openings plus one whole work, set once
// through /choose), scholar (everything in one language, in exchange for checking), paid (everything).
// The reader applies the tier; this service records it, issues free codes (/signup) and counts tutor questions.
// Subscriptions (2026-12-05): Paddle is the seller. Its webhooks arrive at /paddle; a purchase carries the reader's
// code as custom data, a subscription sets the code to paid, and each paid transaction adds tutor questions to the
// code's balance (125 for a month, 1,500 for a year, 3,000 for a top-up). Unused questions stay on the balance.
// Bindings: DB (D1 database), ANTHROPIC_KEY (secret). Optional vars: ALLOWED_ORIGINS, DAILY_CENTS_CAP, ANTHROPIC_BASE.
// For Paddle: PADDLE_WEBHOOK_SECRET (secret), PADDLE_PRICE_MONTH, PADDLE_PRICE_YEAR, PADDLE_PRICE_TOPUP (price ids),
// optional PAID_DAILY_MAX (questions a paid code may ask in one day, default 400).
// For email sign-in: EMAIL (send_email binding), optional MAIL_FROM, LOGIN_ECHO (test copy only).
const MODEL = 'claude-haiku-4-5';
const COST_IN = 0.0001, COST_OUT = 0.0005; // cents per token (Haiku 4.5: $1 / $5 per million)
const SYSTEMS = {
  ask: 'You are the reading tutor inside Lectorium, a reading app for classic texts in their original languages. The reader is focused on one sentence; its data is provided. Rules: answer at exactly the depth asked — a word question gets one or two sentences, not a grammar lecture; a how-does-this-sentence-work question gets the full bridge from the original structure to the English. Never quiz or test the reader. Archaic forms: identify, give the modern equivalent, move on. Plain text only, no markdown. Be concise.',
  check: 'You judge a reader\'s English translation of one sentence by MEANING only — a valid paraphrase is correct; wording and style never matter. Flag only genuine meaning errors: wrong tense, missed or invented content, wrong word sense, false friend. Reply with ONLY JSON, no other text: {"verdict":"right"|"close"|"off","comment":"one short encouraging sentence","errors":[{"quote":"exact words from the attempt","issue":"what it gets wrong, briefly"}]}. Use an empty errors array when there are none.'
};
const DEFAULT_ORIGINS = ['https://zevfarber.github.io'];

function today(){ return new Date().toISOString().slice(0, 10); }
function cors(req, env){
  const o = req.headers.get('Origin') || '';
  const allowed = (env.ALLOWED_ORIGINS ? env.ALLOWED_ORIGINS.split(',') : DEFAULT_ORIGINS).map(s => s.trim());
  return {
    'Access-Control-Allow-Origin': allowed.includes(o) ? o : allowed[0],
    'Access-Control-Allow-Methods': 'POST, OPTIONS',
    'Access-Control-Allow-Headers': 'content-type',
    'Vary': 'Origin'
  };
}
function json(req, env, obj, status = 200){
  return new Response(JSON.stringify(obj), { status, headers: { 'content-type': 'application/json', ...cors(req, env) } });
}
function cleanCode(c){ return String(c || '').trim().toUpperCase().replace(/[^A-Z0-9-]/g, '').slice(0, 32); }
async function getCode(env, code){
  if (!code) return null;
  return await env.DB.prepare('SELECT code, name, daily_limit, active, tier, scope, scope_label, questions, plan, sub_status, period_end, cancel_at FROM codes WHERE code = ?').bind(code).first();
}

async function tutor(req, env, body){
  const code = cleanCode(body.code);
  const row = await getCode(env, code);
  if (!row || !row.active) return json(req, env, { error: 'This invite code is not recognised.' }, 403);
  const system = SYSTEMS[body.mode];
  if (!system) return json(req, env, { error: 'Unknown request.' }, 400);
  const msgs = Array.isArray(body.messages) ? body.messages : [];
  if (!msgs.length || msgs.length > 24) return json(req, env, { error: 'Conversation too long — close and reopen the tutor.' }, 400);
  let chars = 0;
  for (const m of msgs) {
    if (!m || (m.role !== 'user' && m.role !== 'assistant') || typeof m.content !== 'string') return json(req, env, { error: 'Bad message.' }, 400);
    chars += m.content.length;
  }
  if (chars > 16000) return json(req, env, { error: 'Question too long.' }, 400);
  const day = today();
  const used = await env.DB.prepare('SELECT questions FROM usage WHERE code = ? AND day = ?').bind(code, day).first();
  const n = used ? used.questions : 0;
  const paid = row.tier === 'paid';
  const limit = paid ? parseInt(env.PAID_DAILY_MAX || '400') : (row.daily_limit == null ? 40 : row.daily_limit);
  if (paid) {
    if (!(row.questions > 0)) return json(req, env, { error: 'You have used all your tutor questions. You can add more from the Home page.', questions: 0 }, 402);
    if (n >= limit) return json(req, env, { error: 'You have reached today\'s limit for tutor questions. It resets tomorrow.' }, 429);
  } else {
    if (limit <= 0) return json(req, env, { error: 'Questions for the tutor come with a subscription.' }, 403);
    if (n >= limit) return json(req, env, { error: 'You have reached today\'s tutor limit for the beta. It resets tomorrow.' }, 429);
    const cap = parseFloat(env.DAILY_CENTS_CAP || '100');
    const all = await env.DB.prepare("SELECT COALESCE(SUM(u.cents),0) AS c FROM usage u LEFT JOIN codes k ON k.code = u.code WHERE u.day = ? AND COALESCE(k.tier,'beta') <> 'paid'").bind(day).first();
    if (all && all.c >= cap) return json(req, env, { error: 'The tutor has reached its daily budget for the beta. It resets tomorrow.' }, 429);
  }
  const maxTok = Math.min(Math.max(parseInt(body.max_tokens) || 400, 50), 600);
  // TUTOR_FAKE is set only on the test copy of the service: a canned answer, no model call, no cost.
  const r = env.TUTOR_FAKE ? new Response(JSON.stringify({ content: [{ text: 'This is a test answer from the practice service.' }], usage: { input_tokens: 0, output_tokens: 0 } })) : await fetch((env.ANTHROPIC_BASE || 'https://api.anthropic.com') + '/v1/messages', {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'x-api-key': env.ANTHROPIC_KEY, 'anthropic-version': '2023-06-01' },
    body: JSON.stringify({ model: MODEL, max_tokens: maxTok, system, messages: msgs })
  });
  const data = await r.json().catch(() => ({}));
  if (!r.ok) return json(req, env, { error: 'The tutor is unavailable right now. Please try again later.' }, 502);
  const u = data.usage || {};
  const cents = (u.input_tokens || 0) * COST_IN + (u.output_tokens || 0) * COST_OUT;
  await env.DB.prepare('INSERT INTO usage (code, day, questions, cents) VALUES (?, ?, 1, ?) ON CONFLICT(code, day) DO UPDATE SET questions = questions + 1, cents = cents + excluded.cents').bind(code, day, cents).run();
  let left = null;
  if (paid) {
    await env.DB.prepare('UPDATE codes SET questions = questions - 1 WHERE code = ? AND questions > 0').bind(code).run();
    left = Math.max(0, (row.questions || 0) - 1);
  }
  return json(req, env, { text: (data.content || []).map(b => b.text || '').join(''), usage: u, remaining: paid ? left : limit - n - 1, questions: left });
}

async function report(req, env, body){
  const kind = ['correction', 'signup', 'scholar'].includes(body.kind) ? body.kind : 'feedback';
  const text = String(body.body || '').slice(0, 5000).trim();
  if (!text) return json(req, env, { error: 'Empty message.' }, 400);
  const code = cleanCode(body.code) || null;
  await env.DB.prepare('INSERT INTO reports (code, kind, story, sentence, body) VALUES (?, ?, ?, ?, ?)')
    .bind(code, kind, String(body.story || '').slice(0, 120) || null, Number.isInteger(body.sentence) ? body.sentence : null, text).run();
  return json(req, env, { ok: true });
}

/* Free sign-up: one code per email address, no tutor questions, one whole work chosen later through /choose. */
const CODE_LETTERS = 'ABCDEFGHJKLMNPQRSTUVWXYZ';
function newCode(){
  const b = crypto.getRandomValues(new Uint8Array(8));
  let s = '';
  for (let i = 0; i < 4; i++) s += CODE_LETTERS[b[i] % CODE_LETTERS.length];
  return s + '-' + String(1000 + ((b[4] << 8 | b[5]) % 9000));
}
async function ipKey(req){
  const ip = req.headers.get('CF-Connecting-IP') || 'unknown';
  const h = await crypto.subtle.digest('SHA-256', new TextEncoder().encode('lectorium-signup:' + ip));
  return Array.from(new Uint8Array(h)).slice(0, 8).map(x => x.toString(16).padStart(2, '0')).join('');
}
/* Email sign-in (2026-12-05). A reader gives an email address, the service mails a six-digit number, and the number
   returns that address's code: the existing one, or a new free code. The reader never sees the code. Nothing is
   returned for an address without the number, so knowing someone's email opens nothing.
   Bindings: EMAIL (send_email). Optional vars: MAIL_FROM (default connect@lectorium.guide); LOGIN_ECHO=1 on the
   test copy only, which returns the number in the reply so automatic tests can sign in. */
async function sha256hex(t){ return hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t))); }
function cleanEmail(e){ e = String(e || '').trim().toLowerCase().slice(0, 200); return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e) ? e : ''; }
function codeReply(row){
  const paid = row.tier === 'paid';
  return { ok: true, code: row.code, name: row.name || null, tier: row.tier || 'beta', scope: row.scope || null, scopeLabel: row.scope_label || null,
    questions: paid ? (row.questions || 0) : null, plan: paid ? (row.plan || null) : null, periodEnd: paid ? (row.period_end || null) : null,
    cancelAt: paid ? (row.cancel_at || null) : null, subStatus: paid ? (row.sub_status || null) : null };
}
async function login(req, env, body){
  const email = cleanEmail(body.email);
  if (!email) return json(req, env, { error: 'Please enter your email address.' }, 400);
  const day = today(), ip = await ipKey(req);
  const mine = await env.DB.prepare('SELECT n FROM signups WHERE ip = ? AND day = ?').bind(ip, day).first();
  if (mine && mine.n >= 12) return json(req, env, { error: 'Too many sign-in emails from this connection today. Please try again tomorrow.' }, 429);
  const all = await env.DB.prepare('SELECT COALESCE(SUM(n),0) AS c FROM signups WHERE day = ?').bind(day).first();
  if (all && all.c >= parseInt(env.DAILY_SIGNUP_CAP || '300')) return json(req, env, { error: 'Sign-in is busy today. Please try again tomorrow.' }, 429);
  const old = await env.DB.prepare('SELECT day, sent FROM logins WHERE email = ?').bind(email).first();
  const sent = old && old.day === day ? old.sent : 0;
  if (sent >= 5) return json(req, env, { error: 'We have already sent five numbers to this address today. Please use the latest one, or try again tomorrow.' }, 429);
  const b = crypto.getRandomValues(new Uint32Array(1));
  const num = String(b[0] % 1000000).padStart(6, '0');
  const hash = await sha256hex(email + ':' + num), expires = Math.floor(Date.now() / 1000) + 900;
  await env.DB.prepare('INSERT INTO logins (email, hash, expires, tries, day, sent) VALUES (?, ?, ?, 0, ?, ?) ON CONFLICT(email) DO UPDATE SET hash = excluded.hash, expires = excluded.expires, tries = 0, day = excluded.day, sent = excluded.sent')
    .bind(email, hash, expires, day, sent + 1).run();
  await env.DB.prepare('INSERT INTO signups (ip, day, n) VALUES (?, ?, 1) ON CONFLICT(ip, day) DO UPDATE SET n = n + 1').bind(ip, day).run();
  if (env.EMAIL) {
    const from = env.MAIL_FROM || 'connect@lectorium.guide';
    const text = 'Your Lectorium sign-in number is ' + num + '.\n\nType it into the page where you asked for it. It works for 15 minutes.\n\nIf you did not ask for this, you can ignore this message.\n\nLectorium\nhttps://lectorium.guide';
    const html = '<p>Your Lectorium sign-in number is</p><p style="font-size:28px;letter-spacing:4px;font-weight:bold">' + num + '</p><p>Type it into the page where you asked for it. It works for 15 minutes.</p><p>If you did not ask for this, you can ignore this message.</p><p>Lectorium<br><a href="https://lectorium.guide">lectorium.guide</a></p>';
    try { await env.EMAIL.send({ from: { email: from, name: 'Lectorium' }, to: email, subject: 'Your Lectorium sign-in number: ' + num, text, html }); }
    catch(e) { return json(req, env, { error: 'We could not send the email. Please check the address and try again.' }, 502); }
  } else if (!env.LOGIN_ECHO) return json(req, env, { error: 'Sign-in by email is not set up yet.' }, 503);
  return json(req, env, env.LOGIN_ECHO ? { ok: true, echo: num } : { ok: true });
}
/* One box for everyone (2026-12-05, late): the reader gives an email address. A new address gets its free account
   at once, with no number to wait for, so someone who came to pay reaches the payment page in one step. An address
   that already has an account is sent the six-digit number, because returning its access needs proof of the inbox. */
async function start(req, env, body){
  const email = cleanEmail(body.email);
  if (!email) return json(req, env, { error: 'Please enter your email address.' }, 400);
  const have = await env.DB.prepare('SELECT code FROM codes WHERE email = ? AND active = 1 LIMIT 1').bind(email).first();
  if (have) {
    const r = await login(req, env, body);
    if (r.status !== 200) return r;
    const d = await r.json();
    return json(req, env, { ...d, need: 'number' });
  }
  const day = today(), ip = await ipKey(req);
  const mine = await env.DB.prepare('SELECT n FROM signups WHERE ip = ? AND day = ?').bind(ip, day).first();
  if (mine && mine.n >= 12) return json(req, env, { error: 'Too many sign-ups from this connection today. Please try again tomorrow.' }, 429);
  const all = await env.DB.prepare('SELECT COALESCE(SUM(n),0) AS c FROM signups WHERE day = ?').bind(day).first();
  if (all && all.c >= parseInt(env.DAILY_SIGNUP_CAP || '300')) return json(req, env, { error: 'Sign-up is busy today. Please try again tomorrow.' }, 429);
  await env.DB.prepare('INSERT INTO signups (ip, day, n) VALUES (?, ?, 1) ON CONFLICT(ip, day) DO UPDATE SET n = n + 1').bind(ip, day).run();
  let code = '';
  for (let i = 0; i < 6; i++) {
    code = newCode();
    const r = await env.DB.prepare("INSERT OR IGNORE INTO codes (code, name, daily_limit, tier, email, want) VALUES (?, NULL, 0, 'free', ?, NULL)").bind(code, email).run();
    if (r.meta && r.meta.changes) break;
    code = '';
  }
  if (!code) return json(req, env, { error: 'Service error' }, 500);
  const row = await env.DB.prepare('SELECT * FROM codes WHERE code = ?').bind(code).first();
  return json(req, env, { ...codeReply(row), created: true });
}
async function verify(req, env, body){
  const email = cleanEmail(body.email), num = String(body.number || '').replace(/\D/g, '').slice(0, 6);
  if (!email || num.length !== 6) return json(req, env, { error: 'Please enter the six-digit number from the email.' }, 400);
  const row = await env.DB.prepare('SELECT hash, expires, tries FROM logins WHERE email = ?').bind(email).first();
  if (!row || row.expires < Math.floor(Date.now() / 1000)) return json(req, env, { error: 'That number has expired. Please ask for a new one.' }, 403);
  if (row.tries >= 5) return json(req, env, { error: 'Too many tries. Please ask for a new number.' }, 403);
  if (!sameText(row.hash, await sha256hex(email + ':' + num))) {
    await env.DB.prepare('UPDATE logins SET tries = tries + 1 WHERE email = ?').bind(email).run();
    return json(req, env, { error: 'That number is not right. Please check the email and try again.' }, 403);
  }
  await env.DB.prepare('DELETE FROM logins WHERE email = ?').bind(email).run();
  let have = await env.DB.prepare("SELECT * FROM codes WHERE email = ? AND active = 1 ORDER BY CASE tier WHEN 'paid' THEN 0 WHEN 'beta' THEN 1 WHEN 'scholar' THEN 2 ELSE 3 END LIMIT 1").bind(email).first();
  if (!have) {
    const want = String(body.want || '').replace(/\s+/g, ' ').trim().slice(0, 120) || null;
    let code = '';
    for (let i = 0; i < 6; i++) {
      code = newCode();
      const r = await env.DB.prepare("INSERT OR IGNORE INTO codes (code, name, daily_limit, tier, email, want) VALUES (?, NULL, 0, 'free', ?, ?)").bind(code, email, want).run();
      if (r.meta && r.meta.changes) break;
      code = '';
    }
    if (!code) return json(req, env, { error: 'Service error' }, 500);
    have = await env.DB.prepare('SELECT * FROM codes WHERE code = ?').bind(code).first();
    return json(req, env, { ...codeReply(have), created: true });
  }
  return json(req, env, codeReply(have));
}
/* Manage or cancel (2026-12-05): ask Paddle for a signed-in link to this subscriber's own page, so the reader
   does not wait for an emailed link. Needs PADDLE_API_KEY (secret; permission: customer portal sessions, write)
   and PADDLE_API (https://sandbox-api.paddle.com on the test copy; default https://api.paddle.com). */
async function portal(req, env, body){
  const row = await getCode(env, cleanCode(body.code));
  if (!(row && row.active)) return json(req, env, { error: 'Unknown code' }, 403);
  const full = await env.DB.prepare('SELECT customer_id, sub_id FROM codes WHERE code = ?').bind(row.code).first();
  if (!env.PADDLE_API_KEY || !full || !full.customer_id) return json(req, env, { ok: false });
  try {
    const r = await fetch((env.PADDLE_API || 'https://api.paddle.com') + '/customers/' + encodeURIComponent(full.customer_id) + '/portal-sessions', {
      method: 'POST', headers: { 'authorization': 'Bearer ' + env.PADDLE_API_KEY, 'content-type': 'application/json' },
      body: JSON.stringify(full.sub_id ? { subscription_ids: [full.sub_id] } : {}) });
    const d = await r.json().catch(() => ({}));
    const url = d && d.data && d.data.urls && d.data.urls.general && d.data.urls.general.overview;
    return json(req, env, url && /^https:\/\//.test(url) ? { ok: true, url: url } : { ok: false });
  } catch(e) { return json(req, env, { ok: false }); }
}
async function choose(req, env, body){
  const row = await getCode(env, cleanCode(body.code));
  if (!row || !row.active) return json(req, env, { error: 'This code is not recognised.' }, 403);
  if (row.tier !== 'free') return json(req, env, { error: 'This code already opens every text it can.' }, 400);
  if (row.scope) return json(req, env, { ok: true, scope: row.scope, scopeLabel: row.scope_label || null, already: true });
  const work = String(body.work || '').trim().slice(0, 160), label = String(body.label || '').replace(/\s+/g, ' ').trim().slice(0, 160);
  if (!work) return json(req, env, { error: 'No text named.' }, 400);
  await env.DB.prepare("UPDATE codes SET scope = ?, scope_label = ? WHERE code = ? AND tier = 'free' AND scope IS NULL").bind(work, label || work, row.code).run();
  return json(req, env, { ok: true, scope: work, scopeLabel: label || work });
}

/* Paddle webhooks. The signature is HMAC-SHA256 over "<ts>:<raw body>" with the destination's secret. */
function hex(buf){ return Array.from(new Uint8Array(buf)).map(x => x.toString(16).padStart(2, '0')).join(''); }
function sameText(a, b){ if (a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; }
async function paddleSigned(env, raw, header){
  if (!env.PADDLE_WEBHOOK_SECRET || !header) return false;
  const parts = {};
  for (const p of header.split(';')) { const i = p.indexOf('='); if (i > 0) (parts[p.slice(0, i).trim()] = parts[p.slice(0, i).trim()] || []).push(p.slice(i + 1).trim()); }
  const ts = parts.ts && parts.ts[0];
  if (!ts || !parts.h1) return false;
  if (Math.abs(Date.now() / 1000 - parseInt(ts)) > 300) return false;
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(env.PADDLE_WEBHOOK_SECRET), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const mac = hex(await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(ts + ':' + raw)));
  return parts.h1.some(h => sameText(h, mac));
}
function grantFor(env, priceId){
  if (priceId && priceId === env.PADDLE_PRICE_MONTH) return { q: 125, plan: 'month' };
  if (priceId && priceId === env.PADDLE_PRICE_YEAR) return { q: 1500, plan: 'year' };
  if (priceId && priceId === env.PADDLE_PRICE_TOPUP) return { q: 3000, plan: null };
  return null;
}
async function codeForPaddle(env, data){
  const c = cleanCode(data.custom_data && data.custom_data.code);
  if (c) { const r = await env.DB.prepare('SELECT * FROM codes WHERE code = ?').bind(c).first(); if (r) return r; }
  const sub = data.subscription_id || (String(data.id || '').startsWith('sub_') ? data.id : null);
  if (sub) return await env.DB.prepare('SELECT * FROM codes WHERE sub_id = ?').bind(sub).first();
  return null;
}
async function paddleSubscription(env, ev){
  const d = ev.data || {}, row = await codeForPaddle(env, d);
  if (!row) return 'no code';
  const at = ev.occurred_at || new Date().toISOString();
  if (row.sub_id && row.sub_id !== d.id && ['active', 'trialing', 'past_due'].includes(row.sub_status)) return 'other subscription';
  if (row.sub_id === d.id && row.sub_at && row.sub_at > at) return 'older event';
  const on = ['active', 'trialing', 'past_due'].includes(d.status);
  const item = (d.items || []).map(i => grantFor(env, i.price && i.price.id)).find(g => g && g.plan);
  const prev = row.tier === 'paid' ? (row.prev_tier || 'free') : (row.tier || 'free');
  const sc = d.scheduled_change && d.scheduled_change.action === 'cancel' ? d.scheduled_change.effective_at : null;
  await env.DB.prepare('UPDATE codes SET tier = ?, prev_tier = ?, sub_id = ?, customer_id = ?, sub_status = ?, plan = ?, period_end = ?, cancel_at = ?, sub_at = ? WHERE code = ?')
    .bind(on ? 'paid' : prev, prev, d.id, d.customer_id || row.customer_id || null, d.status || null, item ? item.plan : (row.plan || null),
          (d.current_billing_period && d.current_billing_period.ends_at) || null, sc, at, row.code).run();
  return on ? 'paid' : 'ended';
}
async function paddleTransaction(env, ev){
  const d = ev.data || {};
  if (d.status !== 'completed') return 'not completed';
  let q = 0;
  for (const i of (d.items || [])) { const g = grantFor(env, i.price && i.price.id); if (g) q += g.q * Math.max(1, parseInt(i.quantity) || 1); }
  if (!q) return 'no questions';
  const row = await codeForPaddle(env, d);
  if (!row) { await env.DB.prepare('INSERT INTO reports (code, kind, story, body) VALUES (NULL, ?, ?, ?)').bind('payment', 'paddle:' + d.id, '[PAYMENT WITHOUT A CODE] transaction ' + d.id + ', customer ' + (d.customer_id || '?') + ', ' + q + ' questions not granted').run(); return 'no code'; }
  const r = await env.DB.prepare('INSERT OR IGNORE INTO grants (txn_id, code, questions) VALUES (?, ?, ?)').bind(d.id, row.code, q).run();
  if (!(r.meta && r.meta.changes)) return 'already granted';
  await env.DB.prepare('UPDATE codes SET questions = COALESCE(questions, 0) + ?, customer_id = COALESCE(customer_id, ?) WHERE code = ?').bind(q, d.customer_id || null, row.code).run();
  return 'granted ' + q;
}
async function paddleAdjustment(env, ev){
  const d = ev.data || {};
  if (d.action !== 'refund' && d.action !== 'chargeback') return 'ignored';
  if (d.status !== 'approved') return 'not approved';
  const g = await env.DB.prepare('SELECT code, questions, refunded FROM grants WHERE txn_id = ?').bind(d.transaction_id || '').first();
  if (!g) return 'no grant';
  if (g.refunded) return 'already taken back';
  await env.DB.prepare('UPDATE grants SET refunded = 1 WHERE txn_id = ?').bind(d.transaction_id).run();
  await env.DB.prepare('UPDATE codes SET questions = MAX(0, COALESCE(questions, 0) - ?) WHERE code = ?').bind(g.questions, g.code).run();
  await env.DB.prepare('INSERT INTO reports (code, kind, story, body) VALUES (?, ?, ?, ?)').bind(g.code, 'payment', 'paddle:' + d.transaction_id, '[' + String(d.action).toUpperCase() + '] transaction ' + d.transaction_id + ': ' + g.questions + ' questions taken back from ' + g.code + '. If this was a subscription payment, cancel the subscription in Paddle.').run();
  return 'taken back';
}
async function paddle(req, env, raw){
  if (!(await paddleSigned(env, raw, req.headers.get('Paddle-Signature')))) return new Response('bad signature', { status: 401 });
  let ev; try { ev = JSON.parse(raw); } catch(e) { return new Response('bad body', { status: 400 }); }
  const id = String(ev.event_id || ''), type = String(ev.event_type || '');
  if (!id) return new Response('no event id', { status: 400 });
  const seen = await env.DB.prepare('SELECT event_id FROM paddle_events WHERE event_id = ?').bind(id).first();
  if (seen) return new Response('ok (seen)');
  let out = 'ignored';
  if (type.startsWith('subscription.')) out = await paddleSubscription(env, ev);
  else if (type === 'transaction.completed') out = await paddleTransaction(env, ev);
  else if (type === 'adjustment.created' || type === 'adjustment.updated') out = await paddleAdjustment(env, ev);
  await env.DB.prepare('INSERT OR IGNORE INTO paddle_events (event_id, type, result) VALUES (?, ?, ?)').bind(id, type, out).run();
  return new Response('ok');
}

async function visit(req, env, body){
  const code = cleanCode(body.code) || 'NO-CODE';
  const story = String(body.story || '').slice(0, 120);
  if (!story) return json(req, env, { ok: false }, 400);
  const furthest = Math.max(0, parseInt(body.furthest) || 0), total = Math.max(0, parseInt(body.total) || 0);
  await env.DB.prepare('INSERT INTO visits (code, day, story, furthest, total) VALUES (?, ?, ?, ?, ?) ON CONFLICT(code, day, story) DO UPDATE SET furthest = MAX(furthest, excluded.furthest), total = excluded.total')
    .bind(code, today(), story, furthest, total).run();
  return json(req, env, { ok: true });
}

/* Reading progress and goals (2026-12-06). One saved record per account code: which sentences of
   each text have been read, where the reader is, lines read per day and work, and reading goals.
   The reader sends its own copy; the service merges it with the saved one and returns the result,
   so two devices end up with the union of what was read. rpMerge must match rpMerge in index.html. */
function bmOr(a, b){
  const n = Math.max(a.length, b.length); let o = '';
  for (let i = 0; i < n; i++) o += (parseInt(a[i] || '0', 16) | parseInt(b[i] || '0', 16)).toString(16);
  return o;
}
function bmCount(h){ let c = 0; for (const ch of h) { let v = parseInt(ch, 16) || 0; while (v) { c += v & 1; v >>= 1; } } return c; }
function rpMerge(a, b){
  a = a && typeof a === 'object' ? a : {}; b = b && typeof b === 'object' ? b : {};
  const out = { v: 1, s: {}, d: {}, g: {}, off: {}, last: null };
  const as = a.s || {}, bs = b.s || {};
  new Set(Object.keys(as).concat(Object.keys(bs))).forEach(id => {
    const x = as[id], y = bs[id];
    if (!x || !y) { out.s[id] = Object.assign({}, x || y); return; }
    const newer = (y.t || 0) > (x.t || 0) ? y : x, r = bmOr(x.r || '', y.r || '');
    out.s[id] = { r, n: bmCount(r), u: Math.max(x.u || 0, y.u || 0), p: newer.p, t: Math.max(x.t || 0, y.t || 0) };
    const f = [x.f, y.f].filter(Boolean).sort()[0]; if (f) out.s[id].f = f;   // day the part was finished
  });
  [a.d || {}, b.d || {}].forEach(d => Object.keys(d).forEach(day => {
    const o = out.d[day] || (out.d[day] = {});
    Object.keys(d[day] || {}).forEach(w => { o[w] = Math.max(o[w] || 0, +d[day][w] || 0); });
  }));
  [a.g || {}, b.g || {}].forEach(g => Object.keys(g).forEach(w => { if (!out.g[w] || (g[w].made || 0) > (out.g[w].made || 0)) out.g[w] = g[w]; }));
  [a.off || {}, b.off || {}].forEach(f => Object.keys(f).forEach(w => { out.off[w] = Math.max(out.off[w] || 0, +f[w] || 0); }));
  [a.last, b.last].forEach(l => { if (l && l.id && (!out.last || (l.t || 0) > (out.last.t || 0))) out.last = l; });
  out.th = {}; [a.th || {}, b.th || {}].forEach(h => Object.keys(h).forEach(w => { if (!out.th[w] || (h[w].t || 0) > (out.th[w].t || 0)) out.th[w] = h[w]; }));   // texts read through (newest choice wins)
  return out;
}
async function progress(req, env, body){
  const code = cleanCode(body.code);
  const row = await getCode(env, code);
  if (!row || !row.active) return json(req, env, { error: 'This code is not recognised.' }, 403);
  const old = await env.DB.prepare('SELECT data FROM progress WHERE code = ?').bind(code).first();
  let saved = null; try { saved = old ? JSON.parse(old.data) : null; } catch(e) {}
  const merged = rpMerge(saved, body.data);
  const text = JSON.stringify(merged);
  if (text.length > 400000) return json(req, env, { error: 'Progress record too large.' }, 413);
  await env.DB.prepare('INSERT INTO progress (code, data, at) VALUES (?, ?, CURRENT_TIMESTAMP) ON CONFLICT(code) DO UPDATE SET data = excluded.data, at = excluded.at').bind(code, text).run();
  return json(req, env, { ok: true, data: merged });
}

export default {
  async fetch(req, env){
    if (req.method === 'OPTIONS') return new Response(null, { headers: cors(req, env) });
    const path = new URL(req.url).pathname;
    if (req.method === 'GET' && path === '/') return new Response('Lectorium beta service', { headers: cors(req, env) });
    if (req.method !== 'POST') return json(req, env, { error: 'Not found' }, 404);
    const raw = await req.text();
    if (path === '/paddle') { try { return await paddle(req, env, raw); } catch(e) { return new Response('error', { status: 500 }); } }
    let body = {};
    try { body = JSON.parse(raw || '{}'); } catch(e) { return json(req, env, { error: 'Bad request' }, 400); }
    try {
      if (path === '/code') { const row = await getCode(env, cleanCode(body.code)); if (!(row && row.active)) return json(req, env, { ok: false, name: null, tier: null, scope: null, scopeLabel: null }); const r = codeReply(row); delete r.code; return json(req, env, r); }
      if (path === '/tutor') return await tutor(req, env, body);
      if (path === '/report') return await report(req, env, body);
      if (path === '/visit') return await visit(req, env, body);
      if (path === '/progress') return await progress(req, env, body);
      if (path === '/start') return await start(req, env, body);
      if (path === '/login') return await login(req, env, body);
      if (path === '/verify') return await verify(req, env, body);
      if (path === '/signup') return json(req, env, { error: 'Sign-in has changed. Please reload the page.' }, 410);
      if (path === '/choose') return await choose(req, env, body);
      if (path === '/portal') return await portal(req, env, body);
    } catch(e) { return json(req, env, { error: 'Service error' }, 500); }
    return json(req, env, { error: 'Not found' }, 404);
  }
};
