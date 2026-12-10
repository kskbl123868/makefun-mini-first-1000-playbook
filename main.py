#!/usr/bin/env python3
"""Write one short, realistic first-$1,000 playbook to /output/entry.txt."""
from pathlib import Path

ENTRY = (
    "Day 1 ($0-$20: free model tier, spreadsheet, phone): pick local "
    "dentists, plumbers or salons, 4+ stars, 100+ reviews, unanswered "
    "reviews, no online booking. Agent scans Maps/Yelp, lists 120, notes "
    "one flaw each, drafts a 3-line pitch and sample reply to a bad review. "
    "Verify every claim.\n"
    "Days 2-3: contact 40/day (walk-in/phone/email): \"Demo ready: it "
    "drafts review replies and answers booking questions in your voice; "
    "15 minutes?\" Most ignore you; aim for 10 demos on their reviews/FAQs.\n"
    "Offer $250 flat upfront by Zelle (same day) or Stripe (2-3 business "
    "days), live in 48h or refund. Agent drafts replies, answers "
    "hours/prices/services, sends booking reminders; owner approves "
    "sensitive replies.\n"
    "Days 4-7: deliver max 2/day, 2-3h each; agent builds FAQ/config/tests, "
    "you check output. 4 x $250 = $1,000 in week one. If only 2 close, "
    "pitch 40 more, offer two locations $450; floor $200."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 900:
        raise SystemExit(f"entry length {len(text)} outside 1..900")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    back = out.read_text(encoding="utf-8")
    if back != text + "\n":
        raise SystemExit("round-trip mismatch")
    if len(back.strip()) > 900:
        raise SystemExit("written entry exceeds gate")
    print(f"wrote {out} ({len(text)} chars)")


if __name__ == "__main__":
    main()
