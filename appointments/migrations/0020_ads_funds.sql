-- "Available funds" figures copied from Google Ads (Billing), so the Google Ads page can estimate the balance left.
-- The API can't read a prepaid balance, so the latest figure here minus ad spend since then is the estimate.
CREATE TABLE ads_funds (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  amount REAL NOT NULL,          -- rupees, as shown in Google Ads "Available funds"
  at TEXT NOT NULL,              -- IST time the figure was read, "YYYY-MM-DD HH:MM"
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
-- Figure seen on 30 Nov 2026, 8:32 pm (Google Ads overview, Billing card).
INSERT INTO ads_funds (amount, at) VALUES (980.38, '2026-11-30 20:32');
