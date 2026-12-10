-- Website "Request a call back" (owner, 10 Dec 2026). Consent = tapping "Call me back" next to the consent line.
CREATE TABLE callback_requests (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  phone TEXT NOT NULL,
  topic TEXT,
  best_time TEXT,
  page TEXT,
  from_ad INTEGER NOT NULL DEFAULT 0,
  gclid TEXT,
  consent_text TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'new',
  handled_at TEXT,
  handled_by INTEGER,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX idx_callback_status ON callback_requests (status, created_at);
