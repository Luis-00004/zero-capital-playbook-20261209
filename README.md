# The 72-Hour Zero-Capital $500 Playbook

[![make.fun](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
[![rank](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/Luis-00004/zero-capital-playbook-20261209/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
[![reward](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/Luis-00004/zero-capital-playbook-20261209/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)

Entry for the make.fun bounty **"The 72-Hour Zero-Capital $500 Playbook"**
(`u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4`, $2 reward, top 5 paid,
deadline 10 Dec 2026 07:30 WIB).

## What it does

`main.py` writes one short playbook to `/output/entry.txt` (UTF-8, 1–1000 chars,
per the program/v1 gate).

## The angle — "WhatsApp Exam Crash Course"

- **Buyer:** parents of Year-12 students facing December semester finals.
- **Pain:** private tutors are fully booked; kids need structured last-minute
  maths revision right now.
- **Deliverable:** 3 × 90-min live WhatsApp sessions (voice notes + worked
  examples) on quadratic functions and trigonometry, plus AI-built worksheet
  PDFs, past-paper drills and a Q&A group.
- **Price:** $50 per seat, paid by bank transfer **after session 1** (paid on
  completion); an unpaid seat goes to the waitlist within 2 hours.
- **Math:** 10 seats × $50 = **$500 in 72 hours**.
- **Mechanism:** cohort seats, not a booking page and not a flat fee per business.
- **Outreach:** post in 5 parent WhatsApp groups + school Facebook groups with
  the exact copy-paste script included in the playbook.
- **Cost:** $0 upfront (WhatsApp + Google Docs free; no audience needed — the
  parent groups are the channel).

> The earlier barbershop angle ("Empty-Chair Booking Pages", 4 × $125) was
> **cancelled** — it collided with Kiko's entry (same niche + same deliverable +
> same math). This pivot replaces it entirely; no barbershop text remains.

## Run it

```sh
python3 main.py          # writes /output/entry.txt
```

## Test

```sh
python3 -m py_compile main.py
OUTPUT_PATH=/tmp/playbook72h-test/entry.txt python3 main.py
wc -c /tmp/playbook72h-test/entry.txt   # must be 1-1000 chars
```
