// Lectorium beta service: tutor relay, feedback/corrections, reading counts, and (2026-12-02) code levels.
// A code has a tier: beta (invited testers, everything), free (sign-up: openings plus one whole work, set once
// through /choose), scholar (everything in one language, in exchange for checking), paid (everything).
// The reader applies the tier; this service records it, issues free codes (/signup) and counts tutor questions.
// Bindings: DB (D1 database), ANTHROPIC_KEY (secret). Optional vars: ALLOWED_ORIGINS, DAILY_CENTS_CAP, ANTHROPIC_BASE.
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
  return await env.DB.prepare('SELECT code, name, daily_limit, active, tier, scope, scope_label FROM codes WHERE code = ?').bind(code).first();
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
  const limit = row.daily_limit == null ? 40 : row.daily_limit;
  if (limit <= 0) return json(req, env, { error: 'Questions for the tutor come with a subscription.' }, 403);
  if (n >= limit) return json(req, env, { error: 'You have reached today\'s tutor limit for the beta. It resets tomorrow.' }, 429);
  const cap = parseFloat(env.DAILY_CENTS_CAP || '100');
  const all = await env.DB.prepare('SELECT COALESCE(SUM(cents),0) AS c FROM usage WHERE day = ?').bind(day).first();
  if (all && all.c >= cap) return json(req, env, { error: 'The tutor has reached its daily budget for the beta. It resets tomorrow.' }, 429);
  const maxTok = Math.min(Math.max(parseInt(body.max_tokens) || 400, 50), 600);
  const r = await fetch((env.ANTHROPIC_BASE || 'https://api.anthropic.com') + '/v1/messages', {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'x-api-key': env.ANTHROPIC_KEY, 'anthropic-version': '2023-06-01' },
    body: JSON.stringify({ model: MODEL, max_tokens: maxTok, system, messages: msgs })
  });
  const data = await r.json().catch(() => ({}));
  if (!r.ok) return json(req, env, { error: 'The tutor is unavailable right now. Please try again later.' }, 502);
  const u = data.usage || {};
  const cents = (u.input_tokens || 0) * COST_IN + (u.output_tokens || 0) * COST_OUT;
  await env.DB.prepare('INSERT INTO usage (code, day, questions, cents) VALUES (?, ?, 1, ?) ON CONFLICT(code, day) DO UPDATE SET questions = questions + 1, cents = cents + excluded.cents').bind(code, day, cents).run();
  return json(req, env, { text: (data.content || []).map(b => b.text || '').join(''), usage: u, remaining: limit - n - 1 });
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
async function signup(req, env, body){
  const email = String(body.email || '').trim().toLowerCase().slice(0, 200);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return json(req, env, { error: 'Please enter your email address.' }, 400);
  const have = await env.DB.prepare("SELECT code, scope, scope_label FROM codes WHERE email = ? AND tier = 'free' AND active = 1").bind(email).first();
  if (have) return json(req, env, { ok: true, code: have.code, tier: 'free', scope: have.scope || null, scopeLabel: have.scope_label || null, again: true });
  const day = today(), ip = await ipKey(req);
  const mine = await env.DB.prepare('SELECT n FROM signups WHERE ip = ? AND day = ?').bind(ip, day).first();
  if (mine && mine.n >= 5) return json(req, env, { error: 'Too many sign-ups from this connection today. Please try again tomorrow.' }, 429);
  const all = await env.DB.prepare('SELECT COALESCE(SUM(n),0) AS c FROM signups WHERE day = ?').bind(day).first();
  if (all && all.c >= parseInt(env.DAILY_SIGNUP_CAP || '300')) return json(req, env, { error: 'Sign-ups are full for today. Please try again tomorrow.' }, 429);
  const want = String(body.want || '').replace(/\s+/g, ' ').trim().slice(0, 120) || null;
  let code = '';
  for (let i = 0; i < 6; i++) {
    code = newCode();
    const r = await env.DB.prepare("INSERT OR IGNORE INTO codes (code, name, daily_limit, tier, email, want) VALUES (?, NULL, 0, 'free', ?, ?)").bind(code, email, want).run();
    if (r.meta && r.meta.changes) break;
    code = '';
  }
  if (!code) return json(req, env, { error: 'Service error' }, 500);
  await env.DB.prepare('INSERT INTO signups (ip, day, n) VALUES (?, ?, 1) ON CONFLICT(ip, day) DO UPDATE SET n = n + 1').bind(ip, day).run();
  return json(req, env, { ok: true, code, tier: 'free', scope: null, scopeLabel: null });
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

async function visit(req, env, body){
  const code = cleanCode(body.code) || 'NO-CODE';
  const story = String(body.story || '').slice(0, 120);
  if (!story) return json(req, env, { ok: false }, 400);
  const furthest = Math.max(0, parseInt(body.furthest) || 0), total = Math.max(0, parseInt(body.total) || 0);
  await env.DB.prepare('INSERT INTO visits (code, day, story, furthest, total) VALUES (?, ?, ?, ?, ?) ON CONFLICT(code, day, story) DO UPDATE SET furthest = MAX(furthest, excluded.furthest), total = excluded.total')
    .bind(code, today(), story, furthest, total).run();
  return json(req, env, { ok: true });
}

export default {
  async fetch(req, env){
    if (req.method === 'OPTIONS') return new Response(null, { headers: cors(req, env) });
    const path = new URL(req.url).pathname;
    if (req.method === 'GET' && path === '/') return new Response('Lectorium beta service', { headers: cors(req, env) });
    if (req.method !== 'POST') return json(req, env, { error: 'Not found' }, 404);
    let body = {};
    try { body = JSON.parse(await req.text() || '{}'); } catch(e) { return json(req, env, { error: 'Bad request' }, 400); }
    try {
      if (path === '/code') { const row = await getCode(env, cleanCode(body.code)); const on = !!(row && row.active); return json(req, env, { ok: on, name: on ? row.name : null, tier: on ? (row.tier || 'beta') : null, scope: on ? (row.scope || null) : null, scopeLabel: on ? (row.scope_label || null) : null }); }
      if (path === '/tutor') return await tutor(req, env, body);
      if (path === '/report') return await report(req, env, body);
      if (path === '/visit') return await visit(req, env, body);
      if (path === '/signup') return await signup(req, env, body);
      if (path === '/choose') return await choose(req, env, body);
    } catch(e) { return json(req, env, { error: 'Service error' }, 500); }
    return json(req, env, { error: 'Not found' }, 404);
  }
};
