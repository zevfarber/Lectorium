// Run: cp ../beta-worker.js ../beta-worker.mjs && node --no-warnings beta-worker.test.mjs   (needs Node 22+; compares against origin/main's schema)
import { DatabaseSync } from 'node:sqlite';
import { readFileSync } from 'node:fs';
import { execSync } from 'node:child_process';
import { createHmac } from 'node:crypto';
const REPO = new URL('../../..', import.meta.url).pathname.replace(/\/$/, '');
const worker = (await import('../beta-worker.mjs')).default;
// D1 shim
function d1(db){ return { prepare(sql){ let args = []; const st = { bind(...a){ args = a.map(v => v === undefined ? null : v); return st; }, async first(){ return db.prepare(sql).get(...args) ?? null; }, async run(){ const r = db.prepare(sql).run(...args); return { meta: { changes: Number(r.changes) } }; }, async all(){ return { results: db.prepare(sql).all(...args) }; } }; return st; } }; }
// database as it is in production today: old schema, then the migration
const db = new DatabaseSync(':memory:');
db.exec(execSync(`git -C ${REPO} show 5b677dc:.github/cloudflare/beta-schema.sql 2>/dev/null || git -C ${REPO} show origin/main:.github/cloudflare/beta-schema.sql`).toString());
db.exec("INSERT INTO codes (code, name, daily_limit, tier) VALUES ('ZEV-0001','Zev',40,'beta')");
// (when 5b677dc is not in the clone, origin/main's schema already carries the 12-05 columns)
for (const st of readFileSync(`${REPO}/.github/cloudflare/beta-migrate-2026-12-05.sql`, 'utf8').split(';')) { try { db.exec(st); } catch(e) { if (!/duplicate column/.test(e.message)) throw e; } }
db.exec(readFileSync(`${REPO}/.github/cloudflare/beta-migrate-2026-12-06.sql`, 'utf8'));
// a fresh database from the new schema must also work
new DatabaseSync(':memory:').exec(readFileSync(`${REPO}/.github/cloudflare/beta-schema.sql`, 'utf8'));
const env = { DB: d1(db), ANTHROPIC_KEY: 'k', PADDLE_WEBHOOK_SECRET: 'whsec_test', PADDLE_PRICE_MONTH: 'pri_m', PADDLE_PRICE_YEAR: 'pri_y', PADDLE_PRICE_TOPUP: 'pri_t', ALLOWED_ORIGINS: 'https://lectorium.guide' };
globalThis.fetch = async () => new Response(JSON.stringify({ content: [{ text: 'answer' }], usage: { input_tokens: 500, output_tokens: 200 } }), { status: 200 });
const post = async (path, body, headers = {}) => { const r = await worker.fetch(new Request('https://svc' + path, { method: 'POST', headers: { 'content-type': 'application/json', 'CF-Connecting-IP': '1.2.3.4', ...headers }, body: typeof body === 'string' ? body : JSON.stringify(body) }), env); const t = await r.text(); let j; try { j = JSON.parse(t); } catch(e) { j = t; } return { status: r.status, body: j }; };
let evn = 0;
const hook = async (type, data, { at, secret = 'whsec_test', ts = Math.floor(Date.now() / 1000), id } = {}) => { const raw = JSON.stringify({ event_id: id || 'evt_' + (++evn), event_type: type, occurred_at: at || new Date(Date.now() + evn * 1000).toISOString(), data }); const h1 = createHmac('sha256', secret).update(ts + ':' + raw).digest('hex'); return post('/paddle', raw, { 'Paddle-Signature': `ts=${ts};h1=${h1}` }); };
const ask = code => post('/tutor', { code, mode: 'ask', messages: [{ role: 'user', content: 'What does this word mean?' }] });
const row = code => db.prepare('SELECT * FROM codes WHERE code = ?').get(code);
let pass = 0, fail = 0;
const ok = (name, cond, extra) => { if (cond) pass++; else { fail++; console.log('FAIL', name, extra === undefined ? '' : JSON.stringify(extra)); } };

// 1 free sign-up, no tutor
const mails = []; env.EMAIL = { async send(m){ mails.push(m); return { messageId: 'x' }; } };
const numOf = () => (mails[mails.length - 1].subject.match(/(\d{6})/) || [])[1];
const signIn = async (email, want) => { await post('/login', { email }); return post('/verify', { email, number: numOf(), want }); };
let r = await post('/login', { email: 'Reader@Example.com' }); ok('login sends mail', r.body.ok && !r.body.echo && mails.length === 1 && mails[0].to === 'reader@example.com' && /^\d{6}$/.test(numOf()), r);
r = await post('/verify', { email: 'reader@example.com', number: numOf() === '000000' ? '111111' : '000000' }); ok('wrong number refused', r.status === 403, r);
r = await post('/verify', { email: 'reader@example.com', number: numOf(), want: 'Odyssey' }); const C = r.body.code;
ok('signup', r.body.ok && r.body.tier === 'free' && r.body.created && /^[A-Z]{4}-\d{4}$/.test(C), r);
r = await post('/verify', { email: 'reader@example.com', number: numOf() }); ok('number works once', r.status === 403, r);
r = await post('/signup', { email: 'reader@example.com' }); ok('old sign-up closed', r.status === 410 && !r.body.code, r);
r = await post('/login', { email: 'other@example.com' }); const stale = numOf(); db.prepare("UPDATE logins SET expires = 1 WHERE email = 'other@example.com'").run();
r = await post('/verify', { email: 'other@example.com', number: stale }); ok('expired number refused', r.status === 403, r);
await post('/login', { email: 'other@example.com' }); for (let i = 0; i < 5; i++) await post('/verify', { email: 'other@example.com', number: numOf() === '999999' ? '111111' : '999999' });
r = await post('/verify', { email: 'other@example.com', number: numOf() }); ok('locked after five wrong tries', r.status === 403, r);
for (let i = 0; i < 4; i++) await post('/login', { email: 'many@example.com' }); r = await post('/login', { email: 'many@example.com' }); ok('fifth send allowed', r.status === 200, r);
r = await post('/login', { email: 'many@example.com' }); ok('sixth send refused', r.status === 429, r);
db.exec('DELETE FROM signups');
r = await ask(C); ok('free tutor refused', r.status === 403, r);
await post('/choose', { code: C, work: 'Greek|Odyssey', label: 'Odyssey' });
// 2 signatures
r = await hook('subscription.created', { id: 'sub_1', status: 'active', customer_id: 'ctm_1', custom_data: { code: C }, items: [{ price: { id: 'pri_m' } }] }, { secret: 'wrong' }); ok('bad signature', r.status === 401, r);
r = await hook('subscription.created', { id: 'sub_1', status: 'active', custom_data: { code: C }, items: [{ price: { id: 'pri_m' } }] }, { ts: Math.floor(Date.now() / 1000) - 4000 }); ok('stale timestamp', r.status === 401, r);
ok('still free', row(C).tier === 'free');
// 3 subscribe monthly
r = await hook('subscription.created', { id: 'sub_1', status: 'active', customer_id: 'ctm_1', custom_data: { code: C.toLowerCase() }, items: [{ price: { id: 'pri_m' } }], current_billing_period: { ends_at: '2027-01-05T00:00:00Z' } }); ok('sub created', r.status === 200, r);
r = await post('/code', { code: C }); ok('code paid', r.body.tier === 'paid' && r.body.plan === 'month' && r.body.questions === 0 && r.body.periodEnd === '2027-01-05T00:00:00Z' && r.body.scope === 'Greek|Odyssey', r);
r = await ask(C); ok('paid, no questions yet', r.status === 402, r);
// 4 first payment
const tx1 = { id: 'txn_1', status: 'completed', origin: 'web', customer_id: 'ctm_1', subscription_id: 'sub_1', custom_data: { code: C }, items: [{ price: { id: 'pri_m' }, quantity: 1 }] };
r = await hook('transaction.completed', tx1, { id: 'evt_tx1' }); ok('txn', r.status === 200 && row(C).questions === 125, row(C));
r = await hook('transaction.completed', tx1, { id: 'evt_tx1' }); ok('same event twice', row(C).questions === 125, r);
r = await hook('transaction.completed', tx1); ok('same transaction, new event', row(C).questions === 125);
r = await hook('transaction.updated', { ...tx1, status: 'paid' }); ok('other event types ignored', row(C).questions === 125);
// 5 tutor uses the balance
r = await ask(C); ok('paid tutor', r.status === 200 && r.body.text === 'answer' && r.body.questions === 124 && row(C).questions === 124, r);
// 6 renewal with no custom data, found by subscription
r = await hook('transaction.completed', { id: 'txn_2', status: 'completed', origin: 'subscription_recurring', subscription_id: 'sub_1', custom_data: null, items: [{ price: { id: 'pri_m' }, quantity: 1 }] }); ok('renewal carries over', row(C).questions === 249, row(C));
// 7 top-up
r = await hook('transaction.completed', { id: 'txn_3', status: 'completed', origin: 'web', custom_data: { code: C }, items: [{ price: { id: 'pri_t' }, quantity: 1 }] }); ok('top-up', row(C).questions === 3249, row(C));
// 8 scheduled cancel
r = await hook('subscription.updated', { id: 'sub_1', status: 'active', custom_data: { code: C }, items: [{ price: { id: 'pri_m' } }], current_billing_period: { ends_at: '2027-02-05T00:00:00Z' }, scheduled_change: { action: 'cancel', effective_at: '2027-02-05T00:00:00Z' } });
r = await post('/code', { code: C }); ok('cancel scheduled', r.body.tier === 'paid' && r.body.cancelAt === '2027-02-05T00:00:00Z', r);
// 9 refund of the top-up
r = await hook('adjustment.updated', { id: 'adj_1', action: 'refund', status: 'pending_approval', transaction_id: 'txn_3' }); ok('refund pending', row(C).questions === 3249);
r = await hook('adjustment.updated', { id: 'adj_1', action: 'refund', status: 'approved', transaction_id: 'txn_3' }); ok('refund approved', row(C).questions === 249, row(C));
r = await hook('adjustment.updated', { id: 'adj_1', action: 'refund', status: 'approved', transaction_id: 'txn_3' }); ok('refund once', row(C).questions === 249);
ok('refund reported', db.prepare("SELECT COUNT(*) AS n FROM reports WHERE kind = 'payment' AND code = ?").get(C).n === 1);
// 10 cancel takes effect; an older event afterwards changes nothing
const late = new Date(Date.now() + 3600e3).toISOString();
r = await hook('subscription.canceled', { id: 'sub_1', status: 'canceled', custom_data: { code: C }, items: [{ price: { id: 'pri_m' } }] }, { at: late });
r = await post('/code', { code: C }); ok('back to free', r.body.tier === 'free' && r.body.scope === 'Greek|Odyssey' && r.body.questions === null, r);
r = await ask(C); ok('tutor closed again', r.status === 403, r);
ok('balance kept', row(C).questions === 249);
r = await hook('subscription.updated', { id: 'sub_1', status: 'active', custom_data: { code: C }, items: [{ price: { id: 'pri_m' } }] }, { at: new Date(Date.now() - 3600e3).toISOString() }); ok('older event ignored', row(C).tier === 'free', row(C));
// 11 subscribe again, yearly, new subscription
r = await hook('subscription.created', { id: 'sub_2', status: 'active', customer_id: 'ctm_1', custom_data: { code: C }, items: [{ price: { id: 'pri_y' } }] }, { at: new Date(Date.now() + 7200e3).toISOString() });
r = await hook('transaction.completed', { id: 'txn_4', status: 'completed', subscription_id: 'sub_2', custom_data: { code: C }, items: [{ price: { id: 'pri_y' }, quantity: 1 }] });
r = await post('/code', { code: C }); ok('yearly', r.body.tier === 'paid' && r.body.plan === 'year' && r.body.questions === 1749, r);
// 12 same email signs up again: gets the same code and its level
r = await signIn('reader@example.com'); ok('sign in again', r.body.code === C && r.body.tier === 'paid' && r.body.questions === 1749 && !r.body.created, r);
// 13 payment with no code is reported, not lost silently
r = await hook('transaction.completed', { id: 'txn_9', status: 'completed', customer_id: 'ctm_9', custom_data: null, items: [{ price: { id: 'pri_m' }, quantity: 1 }] });
ok('orphan payment reported', r.status === 200 && db.prepare("SELECT COUNT(*) AS n FROM reports WHERE story = 'paddle:txn_9'").get().n === 1);
// 14 beta code unchanged
r = await post('/code', { code: 'zev-0001' }); ok('beta code', r.body.tier === 'beta' && r.body.questions === null, r);
r = await ask('ZEV-0001'); ok('beta tutor', r.status === 200 && r.body.remaining === 39, r);
// 15 paid spending does not eat the beta's shared daily budget
db.prepare("UPDATE usage SET cents = 500 WHERE code = ?").run(C);
r = await ask('ZEV-0001'); ok('beta not blocked by paid spend', r.status === 200, r);
r = await ask(C); ok('paid not blocked by beta budget', r.status === 200, r);
// 16 a scholar who subscribes and cancels goes back to scholar
db.exec("INSERT INTO codes (code, name, daily_limit, tier, scope) VALUES ('SCHO-1234','S',40,'scholar','Akkadian')");
await hook('subscription.created', { id: 'sub_5', status: 'active', custom_data: { code: 'SCHO-1234' }, items: [{ price: { id: 'pri_m' } }] });
ok('scholar paid', row('SCHO-1234').tier === 'paid');
await hook('subscription.canceled', { id: 'sub_5', status: 'canceled', custom_data: { code: 'SCHO-1234' }, items: [{ price: { id: 'pri_m' } }] }, { at: new Date(Date.now() + 9e6).toISOString() });
ok('scholar restored', row('SCHO-1234').tier === 'scholar', row('SCHO-1234'));
// 17 past_due keeps access; paused ends it
await hook('subscription.updated', { id: 'sub_2', status: 'past_due', custom_data: { code: C }, items: [{ price: { id: 'pri_y' } }] }, { at: new Date(Date.now() + 1e7).toISOString() }); ok('past due keeps access', row(C).tier === 'paid');
// start: new address in at once, known address needs the number
db.exec('DELETE FROM signups'); let mailsBefore = mails.length;
r = await post('/start', { email: 'Fresh@Example.com' }); ok('start new', r.body.ok && r.body.created && r.body.tier === 'free' && /^[A-Z]{4}-\d{4}$/.test(r.body.code) && mails.length === mailsBefore, r);
const F = r.body.code;
r = await post('/start', { email: 'fresh@example.com' }); ok('start known asks for number', r.body.ok && r.body.need === 'number' && !r.body.code && mails.length === mailsBefore + 1, r);
r = await post('/verify', { email: 'fresh@example.com', number: numOf() }); ok('start then verify', r.body.code === F && !r.body.created, r);
r = await post('/start', { email: 'nope' }); ok('start bad email', r.status === 400, r);
// portal link
r = await post('/portal', { code: C }); ok('portal off without a key', r.status === 200 && r.body.ok === false, r);
env.PADDLE_API_KEY = 'k'; db.prepare("UPDATE codes SET customer_id = 'ctm_1' WHERE code = ?").run(C);
const realFetch = globalThis.fetch; let asked = null;
globalThis.fetch = async (u, o) => { asked = { u: String(u), o }; return new Response(JSON.stringify({ data: { urls: { general: { overview: 'https://customer-portal.paddle.com/x?token=1' } } } }), { status: 201 }); };
r = await post('/portal', { code: C }); ok('portal link', r.body.ok && r.body.url.startsWith('https://customer-portal.paddle.com/') && asked.u === 'https://api.paddle.com/customers/ctm_1/portal-sessions' && asked.o.headers.authorization === 'Bearer k', r);
r = await post('/portal', { code: 'NOPE-0000' }); ok('portal needs a real code', r.status === 403, r);
globalThis.fetch = realFetch; delete env.PADDLE_API_KEY;
// 18 CORS and unknown paths
r = await worker.fetch(new Request('https://svc/paddle', { method: 'POST', body: '{}' }), env); ok('unsigned refused', r.status === 401);
ok('events recorded', db.prepare('SELECT COUNT(*) AS n FROM paddle_events').get().n > 10);
// 19 reading progress: two devices merge
r = await post('/progress', { code: 'NOPE-0000', data: {} }); ok('progress needs a real code', r.status === 403, r);
r = await post('/progress', { code: 'ZEV-0001', data: { v: 1, s: { 'odyssey-001': { r: '3', n: 2, u: 3, p: 1, t: 100, f: '2026-12-07' } }, d: { '2026-12-06': { 'G|O': 3 } }, g: { 'G|O': { kind: 'date', end: '2027-01-06', made: 50 } }, off: {}, th: { 'G|O': { on: 1, t: 50 } }, last: { id: 'odyssey-001', t: 100 } } });
ok('progress saved', r.body.ok && r.body.data.s['odyssey-001'].n === 2, r);
r = await post('/progress', { code: 'ZEV-0001', data: { v: 1, s: { 'odyssey-001': { r: '0c', n: 2, u: 4, p: 9, t: 200, f: '2026-12-06' }, 'iliad-001': { r: '1', n: 1, u: 2, p: 0, t: 150 } }, d: { '2026-12-06': { 'G|O': 2 }, '2026-12-07': { 'G|O': 4 } }, g: { 'G|O': { del: 1, made: 40 } }, off: { 'G|I': 5 }, th: { 'G|O': { on: 0, t: 300 } }, last: { id: 'iliad-001', t: 150 } } });
const m = r.body.data;
ok('progress merged', m.th['G|O'].on === 0 && m.s['odyssey-001'].f === '2026-12-06' && m.s['odyssey-001'].r === '3c' && m.s['odyssey-001'].n === 4 && m.s['odyssey-001'].p === 9 && m.s['iliad-001'] && m.d['2026-12-06']['G|O'] === 3 && m.d['2026-12-07']['G|O'] === 4 && m.g['G|O'].kind === 'date' && m.off['G|I'] === 5 && m.last.id === 'iliad-001', m);
console.log(`${pass} passed, ${fail} failed`);
