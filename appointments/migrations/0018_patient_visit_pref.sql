-- Where the patient wants therapy: 'clinic', 'home', 'online' or 'any' (NULL = not asked).
ALTER TABLE patients ADD COLUMN visit_pref TEXT;
