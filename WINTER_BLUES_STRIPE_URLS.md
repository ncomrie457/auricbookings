# Winter Blues — what to paste into each Stripe payment link

In Stripe: **Payment link → After payment → Redirect customers to your
website**, then paste that session's URL below.

Use the `?paid=` URLs, not the bare calendar ones. They open the
confirmation screen for that exact session — right time, right date,
Add to Calendar in Google, Apple, Outlook, Office 365 and .ics — which
is also how Sep 13, Oct 10, Nov 21 and Nov 22 are wired. A bare
calendar link would drop someone who just paid onto a calendar page
with no confirmation that their spot is booked.

All six were fetched and checked: each resolves to its own session with
five working calendar buttons.

---

## Saturday, January 23 · Maison Luxe, Brooklyn

| Time | Stripe link ends | Redirect URL to paste |
| --- | --- | --- |
| 12:30 PM | `…9sk0v` | `https://book.auricmovement.com/?paid=winterbk&s=wb23_1230` |
| 1:30 PM | `…9sk0w` | `https://book.auricmovement.com/?paid=winterbk&s=wb23_130` |
| 2:30 PM | `…9sk0x` | `https://book.auricmovement.com/?paid=winterbk&s=wb23_230` |

## Sunday, January 31 · Valley Studio, West Hempstead

| Time | Stripe link ends | Redirect URL to paste |
| --- | --- | --- |
| 10:30 AM | `…9sk0y` | `https://book.auricmovement.com/?paid=wintervs&s=wb31_1030` |
| 11:30 AM | `…9sk0z` | `https://book.auricmovement.com/?paid=wintervs&s=wb31_1130` |
| 12:30 PM | `…9sk0A` | `https://book.auricmovement.com/?paid=wintervs&s=wb31_1230` |

**Match the time to the right product.** The `s=` value is what decides
which session the confirmation screen names. Put the 1:30 URL on the
12:30 product and that guest is told they are booked for 1:30.

---

## The bare calendar links

Only if you want a calendar link on its own — in an email, a DM, a
reminder. Not for the Stripe redirect.

**Jan 23 · Maison Luxe**
- 12:30 PM — `https://book.auricmovement.com/calendar/add/?e=winter-blues-bk-1230pm`
- 1:30 PM — `https://book.auricmovement.com/calendar/add/?e=winter-blues-bk-130pm`
- 2:30 PM — `https://book.auricmovement.com/calendar/add/?e=winter-blues-bk-230pm`

**Jan 31 · Valley Studio**
- 10:30 AM — `https://book.auricmovement.com/calendar/add/?e=winter-blues-vs-1030am`
- 11:30 AM — `https://book.auricmovement.com/calendar/add/?e=winter-blues-vs-1130am`
- 12:30 PM — `https://book.auricmovement.com/calendar/add/?e=winter-blues-vs-1230pm`

---

## One thing to know before you test

Both dates are still **hidden drafts**. The confirmation screens work
and the redirect URLs above resolve, but the event cards are off the
page until I clear the two draft flags.

To check a redirect yourself before going live, add `&preview=1`:

`https://book.auricmovement.com/?paid=winterbk&s=wb23_1230&preview=1`
