#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook — entry program.

Writes one short, specific, followable playbook to /output/entry.txt
(the make.fun program/v1 harness gate: UTF-8 text, 1-1000 chars).

Angle: "WhatsApp Exam Crash Course" — a 3-day Year-12 maths finals
crash course sold as cohort seats over WhatsApp.
Buyer: parents of Year-12 students facing December finals.
Pain: private tutors are fully booked; kids need structured
last-minute revision right now.
Deliverable: 3 x 90-min live WhatsApp sessions (voice notes + worked
examples) on quadratics and trigonometry, plus worksheet PDFs,
past-paper drills and a Q&A group.
Price: $50 per seat, paid by bank transfer AFTER session 1.
Math: 10 seats x $50 = $500. An unpaid seat goes to the waitlist
within 2 hours. Outreach: parent WhatsApp groups + school Facebook
groups, exact script included in the playbook.
Zero upfront capital: WhatsApp + Google Docs are free; no audience
needed — the parent groups are the channel.
"""
import os
from pathlib import Path

PLAYBOOK = """72-HOUR $500 PLAYBOOK: WHATSAPP EXAM CRASH COURSE
Buyer: parents of Year-12 students facing December finals. Pain: private tutors are fully booked; kids need structured last-minute revision.
Hrs 0-8: With your AI assistant build 3 x 90-min live WhatsApp sessions (voice notes + worked examples) on quadratics and trigonometry, plus worksheet PDFs, past-paper drills, Q&A group. Post in 5 parent WhatsApp + school Facebook groups: "Year-12 maths finals crash course — 3 live 90-min sessions, worksheets + past-paper drills, $50 a seat, pay only after session 1. 10 seats, first come first served. Reply YES to book."
Hrs 24-36: Confirm the first 10 YES replies, keep a waitlist of 5. Send session times + bank-transfer note.
Hrs 48-52: Run session 1 live on WhatsApp. Collect $50/seat by bank transfer right after; any unpaid seat goes to the waitlist within 2 hours (by hr 54, inside 72h). 10 x $50 = $500. Cost $0: WhatsApp + Google Docs free; no audience needed, parent groups are the channel."""


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    text = PLAYBOOK.strip() + "\n"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out} ({len(text.encode('utf-8'))} bytes, "
          f"{len(text)} chars)")


if __name__ == "__main__":
    main()
