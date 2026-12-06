-- Reading progress and goals, 2026-12-06. Run once in the D1 console of lectorium-beta (and lectorium-test).
CREATE TABLE IF NOT EXISTS progress (code TEXT PRIMARY KEY, data TEXT, at TEXT DEFAULT CURRENT_TIMESTAMP);
