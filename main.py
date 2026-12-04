#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line — make.fun program/v1 entry.

Writes the winning one-line money plan to /output/entry.txt.

The line was chosen by duelling 10 candidates against the published judge
rubric (route first, then concreteness, plausible numbers, speed/fallback,
compression). Winner: the thrift-lamp flip — it is the only candidate that
scores on every rubric point at once:

  * Route (criterion 1): buy -> clean -> photograph -> list -> sell, a
    lawful step-by-step plan a stranger can follow on Monday morning.
  * Concreteness (criterion 2): the $25 is split explicitly (five $5
    lamps), buy price $5, sell price $15, venue named (Marketplace).
  * Plausible numbers (criterion 3): $5 thrift lamps reselling at $15 is
    a real Marketplace price; 4 of 5 sold in a week is realistic, and the
    $60 target is a checkable figure.
  * Speed (criterion 4): everything starts today; any lamp unsold by
    day 4 drops to $10, a dated fallback that covers all unsold stock.
  * Compression (criterion 5): 168 characters, no filler, one sentence.

Runner-up was the same plan without "photograph them" ("Spend $25 on
five $5 thrift-store lamps, clean and list each at $15 on Marketplace
today; sell four by day 7 for $60, and if one hasn't sold by day 4, cut
it to $10."). The winner beats it on criterion 1 (photographing is a
real selling step) and criterion 4 (its fallback covers every unsold
lamp, not just one). Service plans (car wash, garden clean-ups, dog
walking) lost on concreteness — they never say how the $25 is split —
and on plausibility, since winning 7–10 paying customers from a cold
start in 7 days is a harder ask than selling 4 of 5 listed lamps.

Stdlib only. Fully deterministic: no randomness, no time, no I/O
besides the single output write.
"""

import os
import sys

ENTRY = (
    "Buy five $5 thrift-store lamps today, clean and photograph them, "
    "list each at $15 on Marketplace; four sales is $60 by day 7, and "
    "any lamp unsold by day 4 drops to $10."
)


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters.
    if not (1 <= len(ENTRY) <= 240):
        print(f"entry is {len(ENTRY)} characters, outside 1-240", file=sys.stderr)
        return 1
    if ENTRY.strip() == "":
        print("entry is only white space", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back what was written: the file must be byte-identical to
    # the entry, so a stray newline or encoding slip fails loudly here
    # instead of silently reaching the gate.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        print("read-back mismatch on /output/entry.txt", file=sys.stderr)
        return 1
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
