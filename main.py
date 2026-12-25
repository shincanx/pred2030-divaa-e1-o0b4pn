#!/usr/bin/env python3
"""Surge Pricing at the Front Door — one-line 2030 prediction, entry 1.

Craft notes for this specific line, kept with the code so the choice
of every word stays visible:

- The prediction starts from a thing renters already half-accept:
  the landlord-installed smart lock, justified as security, quietly
  logging every arrival the tenant makes.
- Surge pricing is borrowed from ride-hailing, where people already
  grumble and pay anyway; moving that mechanic to the front door is
  the eerie step, because home is supposed to be the one place the
  meter stops running.
- Three triggers escalate the joke in one breath: coming home late
  (the lock as curfew), coming home drunk (the lock as judgmental
  parent), and arriving with an unapproved guest (the lock as a
  bouncer with a guest list the tenant never wrote).
- Guest approval is the darkest detail, because it turns hospitality
  into a permission flow and makes the landlord a silent third party
  in every visit, date, and overnight stay.
- The plausibility comes from incentives, not gadgets: landlords
  monetize amenities, platforms monetize behaviour, and a lock that
  can tell who arrived, when, and in what state is a billing surface
  waiting for a pricing page.
- Deliberately no robot butler, no flying car, no moon colony: those
  are the recycled 2030 jokes, and they predict spectacle instead of
  the small, annoying invoice that actually changes daily life.
- Quotability test: the line survives being repeated at a dinner
  table with no setup, because everyone has paid a surge fare and
  everyone has fumbled with a door they supposedly own the key to.
- Length discipline: one sentence, plain words, the punchline lands
  on the unapproved guest rather than on a technical explanation.
"""

import os

LINE = (
    "In 2030 your landlord's smart lock will charge surge pricing "
    "for coming home late, drunk, or with a guest it hasn't approved."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
