-- ════════════════════════════════════════════════════════════════════
--  The 2027 form's "reformer or mat?" answer, plus the two columns it
--  depends on.
--
--  WHY ALL THREE: when equipment has no column of its own the form folds
--  the answer into the front of preferred_times ("Reformer only —
--  Weekend mornings") and the admin panel reads both shapes. That
--  fallback only works if preferred_times exists. If it does not, the
--  form drops to name/email/phone and the answer is discarded at save
--  time — so this file adds location and preferred_times first.
--
--  An earlier version of this file added equipment alone and then read
--  preferred_times back, which failed with 42703 on a database that had
--  never had the location columns added, and Supabase rolled the whole
--  thing back. Running all three in order is what fixes that.
--
--  Already ran BLOOMING_INTEREST_LOCATION_SETUP.sql? Then the first two
--  lines do nothing and you lose nothing by running this.
--
--  Additive and safe to re-run. Existing rows read NULL in the new
--  columns, which is accurate: they were never asked, or the answer was
--  dropped before the column existed. Those answers cannot be recovered.
--
--  HOW TO RUN: Supabase → SQL Editor → paste → Run.
-- ════════════════════════════════════════════════════════════════════

alter table public.blooming_interest
  add column if not exists location text;

alter table public.blooming_interest
  add column if not exists preferred_times text;

alter table public.blooming_interest
  add column if not exists equipment text;

--  Read it back. Rows that answered while preferred_times existed but
--  equipment did not carry the answer at the front of preferred_times;
--  this is where you would see them, and there is no need to tidy them
--  up — the panel reads both. Rows from before either column existed
--  read NULL throughout: those answers were discarded at save time.
select name, email, phone, location, equipment, preferred_times, created_at
from   public.blooming_interest
where  source in ('2027-interest','riddim-interest')
    or event  in ('auric-2027','riddim-kompa-next')
order  by created_at;
