-- Stage chosen by hand on the Patients page ('to_book', 'consult_booked', 'pending', 'sessions_to_book', 'therapy').
-- The shown stage is the later of this and what the schedule says, so the schedule still moves patients forward.
ALTER TABLE patients ADD COLUMN journey_tag TEXT;
