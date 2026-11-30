# Getting off the $248/year email bill

Written Nov 30 2026, after cancelling the EmailJS paid plan ($20.66/mo).
No events until January, so there is room to do this properly.

---

## Do this first — it is time-sensitive

**About 30 of your email templates exist only inside the EmailJS
dashboard.** There is no copy in this repository. If that account ever
lapses, gets locked, or you lose the login, they are gone — and they
represent weeks of design work.

Among them:

| Template | What it is |
| --- | --- |
| `template_6i1srps` | Pilates participant confirmation |
| `template_pdfnmgu` | Riddim & Kompa confirmation |
| `template_rvzyaff` | 1-week reminder |
| `template_kx1d3td` / `template_1lv10up` | payment pending / confirmed |
| `template_6qkcf8j` | admin notification |
| `template_y50ixp4`, `template_upkcys7` | waitlist + waitlist-opened |
| `template_n2g8qps`, `template_r9qts6s`, `template_hs76rf1` | the three corporate ones |
| `template_zdlbyba`, `template_5rk24rx`, `template_ijeap1o` | Mat & Chat founding, friend invite, Club welcome |

…and roughly twenty more.

**What to do:** in EmailJS, open each template, switch to the Code/HTML
view, copy everything, and save it. Send them to me and I will commit
each one as a proper `*_TEMPLATE.html` file with a header saying which
variable it belongs to — the same shape as the 34 already here.

Do this while the account still works. It costs an hour and it is the
only step that cannot be undone later.

---

## Why you were paying

The site is a single static page in a **public** repository. A sending
API key cannot live in it — anyone could read it and send mail as you.
EmailJS exists to solve exactly that: the browser calls EmailJS, EmailJS
holds the key.

But look at what is actually delivering your mail. `service_ieahnue` is
**Resend-backed**, sending from your verified `book@auricmovement.com`.
Resend is doing the work. EmailJS is the doorman you were paying
$248/year for.

Resend's own free tier: **3,000 emails a month, 100 a day**, one
verified domain — which you already have.

---

## The three options

### A. Stay on EmailJS free — $0, no work

200 emails a month. Nothing to change; cancelling should have dropped
you here automatically.

**Check two things in the dashboard:** that sends through the Resend
service still succeed on the free plan (a custom service is sometimes a
paid feature), and what your actual monthly volume has been — History
will tell you.

Rough shape of one reformer date: 12–18 guests × confirmation +
reminder + thank-you ≈ 40–55, plus waitlist and admin mail. Two dates in
a month puts you near 150. A month like this November — Nov 21, Nov 22
and a private event — would go over 200.

**Verdict:** fine as a bridge. Thin as a permanent answer.

### B. Supabase Edge Function + Resend direct — $0, real work

You already have the pattern: `supabase/functions/stripe-webhook/` is a
server-side function holding secrets and sending mail. One more
function, `send-email`, holds the Resend key and renders a template from
this repo.

- Resend free: 3,000/month — roughly 15× your current ceiling
- Supabase Edge Functions free: 500,000 invocations/month
- **Cost: $0**

**What it takes:**

1. One edge function (~150 lines, same shape as the Stripe one)
2. One `auricSend(template, params)` helper replacing 51 `emailjs.send`
   call sites — mechanical, not clever
3. Templates move into the repo and render server-side; the `{{var}}`
   syntax you already write stays the same

**The part that matters more than the money:** your templates stop
living in a dashboard. Every one becomes a file, reviewed and
versioned. That ends a failure you have already hit twice — the Turkey
Burn thank-you that still said "later today" after you asked for
"tomorrow morning" because the edit never got pasted in, and the photos
email that landed on top of the thank-you and overwrote it. Neither is
possible once the file is the source of truth.

**Verdict:** the right answer. Needs December.

### C. Another provider — not worth it

Brevo (300/day free) and MailerSend (3,000/mo free) are real options,
but each still needs a server-side relay for the same key-safety
reason, and you would re-verify a domain you have already verified with
Resend. More work than B for no gain.

---

## Suggested sequence

| When | What |
| --- | --- |
| This week | Export the ~30 dashboard-only templates. Confirm free-tier sends still work. |
| December | Build `send-email`. Migrate templates to files. Convert call sites a few at a time, highest-traffic first: confirmation → reminder → thank-you. |
| Late December | Run a full booking end to end on the new path with EmailJS still wired as fallback. |
| January | First real event on Resend. Cut EmailJS loose once a date has run clean. |

Nothing here is urgent except the export. There are no events until
January, the site is sending nothing right now either way, and bookings,
Stripe and the Auric Club are untouched by any of it.

---

## What breaks in the meantime

Nothing structural. Registrations write straight to Supabase; Stripe is
separate. Guests still get the on-screen confirmation with Add to
Calendar buttons.

What they do not get is email. If free-tier sends turn out not to work,
the site currently promises a confirmation email in about a dozen places
("that's how you know your spot is officially secured"). Say the word
and I will soften those and put the details — date, time, venue, what to
bring — on the confirmation screen instead. Reversible when the new path
is live.
