-- Lectorium beta service database (D1 "lectorium-beta"). Original tables 2026-10-04; code levels 2026-12-02.
CREATE TABLE IF NOT EXISTS codes (code TEXT PRIMARY KEY, name TEXT, daily_limit INTEGER DEFAULT 40, active INTEGER DEFAULT 1, created TEXT DEFAULT CURRENT_TIMESTAMP,
  tier TEXT DEFAULT 'beta', scope TEXT, scope_label TEXT, email TEXT, want TEXT,
  questions INTEGER DEFAULT 0, plan TEXT, sub_id TEXT, customer_id TEXT, sub_status TEXT, period_end TEXT, cancel_at TEXT, sub_at TEXT, prev_tier TEXT);
CREATE TABLE IF NOT EXISTS usage (code TEXT, day TEXT, questions INTEGER DEFAULT 0, cents REAL DEFAULT 0, PRIMARY KEY (code, day));
CREATE TABLE IF NOT EXISTS reports (id INTEGER PRIMARY KEY AUTOINCREMENT, at TEXT DEFAULT CURRENT_TIMESTAMP, code TEXT, kind TEXT, story TEXT, sentence INTEGER, body TEXT, done INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS visits (code TEXT, day TEXT, story TEXT, furthest INTEGER DEFAULT 0, total INTEGER DEFAULT 0, PRIMARY KEY (code, day, story));
CREATE TABLE IF NOT EXISTS signups (ip TEXT, day TEXT, n INTEGER DEFAULT 0, PRIMARY KEY (ip, day));
CREATE INDEX IF NOT EXISTS codes_email ON codes (email);

-- Subscriptions through Paddle, 2026-12-05. On an existing database run the ALTERs in beta-migrate-2026-12-05.sql.
CREATE TABLE IF NOT EXISTS grants (txn_id TEXT PRIMARY KEY, code TEXT, questions INTEGER, at TEXT DEFAULT CURRENT_TIMESTAMP, refunded INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS paddle_events (event_id TEXT PRIMARY KEY, at TEXT DEFAULT CURRENT_TIMESTAMP, type TEXT, result TEXT);
CREATE INDEX IF NOT EXISTS codes_sub ON codes (sub_id);
CREATE TABLE IF NOT EXISTS logins (email TEXT PRIMARY KEY, hash TEXT, expires INTEGER, tries INTEGER DEFAULT 0, day TEXT, sent INTEGER DEFAULT 0);
-- Reading progress and goals, 2026-12-06: one merged record per account code (see progress() in beta-worker.js).
CREATE TABLE IF NOT EXISTS progress (code TEXT PRIMARY KEY, data TEXT, at TEXT DEFAULT CURRENT_TIMESTAMP);
