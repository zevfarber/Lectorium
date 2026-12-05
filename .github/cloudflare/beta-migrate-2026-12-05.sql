-- Adds the subscription columns and tables to a database created before 2026-12-05. Run once.
ALTER TABLE codes ADD COLUMN questions INTEGER DEFAULT 0;
ALTER TABLE codes ADD COLUMN plan TEXT;
ALTER TABLE codes ADD COLUMN sub_id TEXT;
ALTER TABLE codes ADD COLUMN customer_id TEXT;
ALTER TABLE codes ADD COLUMN sub_status TEXT;
ALTER TABLE codes ADD COLUMN period_end TEXT;
ALTER TABLE codes ADD COLUMN cancel_at TEXT;
ALTER TABLE codes ADD COLUMN sub_at TEXT;
ALTER TABLE codes ADD COLUMN prev_tier TEXT;
CREATE TABLE IF NOT EXISTS grants (txn_id TEXT PRIMARY KEY, code TEXT, questions INTEGER, at TEXT DEFAULT CURRENT_TIMESTAMP, refunded INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS paddle_events (event_id TEXT PRIMARY KEY, at TEXT DEFAULT CURRENT_TIMESTAMP, type TEXT, result TEXT);
CREATE INDEX IF NOT EXISTS codes_sub ON codes (sub_id);
CREATE TABLE IF NOT EXISTS logins (email TEXT PRIMARY KEY, hash TEXT, expires INTEGER, tries INTEGER DEFAULT 0, day TEXT, sent INTEGER DEFAULT 0);
