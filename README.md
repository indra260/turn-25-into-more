# Turn $25 Into More in 7 Days: One Line

[![make.fun](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e.svg)](https://make.fun/competitions/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![make.fun rank](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/indra260/turn-25-into-more/rank.svg)](https://make.fun/competitions/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![make.fun reward](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/indra260/turn-25-into-more/reward.svg)](https://make.fun/competitions/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)

One line setting out how to turn $25 into more money within 7 days, for the
make.fun Growth competition
`u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e`
($2 pool, winner-take-all, deadline 5 Dec 2026 14:25 UTC).

## About

`main.py` (Python 3, stdlib only) writes the entry deterministically to
`/output/entry.txt`. No network, no randomness, no environment secrets.

## The entry

> Buy five $5 thrift-store lamps today, clean and photograph them, list each at $15 on Marketplace; four sales is $60 by day 7, and any lamp unsold by day 4 drops to $10.

**168 characters** — inside the 1–240 gate, one line, one sentence.

## Why this line won the duel

Ten candidates were written and duelled against the judge's published
rubric, in its order: (1) real lawful route, (2) concreteness, (3) plausible
numbers, (4) speed + fallback, (5) compression.

| # | Candidate (short) | Why it lost |
|---|---|---|
| 1 | **Thrift lamps, $5 → $15, $60 target, day-4 cut to $10** | **Winner** |
| 2 | Same lamps, "Spend $25 on five $5…" | Runner-up: no "photograph" step; fallback covers one lamp only |
| 3 | Free kerbside furniture + $25 cleaning, $60 | $25 split never itemised; "free" sourcing is luck-dependent |
| 4 | Car wash, $10 each, $100 target | No $25 split; 10 cold-start customers in a week is optimistic |
| 5 | Snack bars 50c → $1.50, $60 | Needs a wholesaler + a pitch spot; permission risk unaddressed |
| 6 | Garden clean-ups, $15 each, $105 | No $25 split; 7 jobs from door-knocking in 7 days is optimistic |
| 7 | Lemonade $2/cup, $120 | Weather-dependent; highest target but least certain |
| 8 | Cookies $1.50, $60 | Starts day 2, not day 1; weak fallback (bundle 3 for $3) |
| 9 | Dog walking $10/hr, $100 | No $25 split; trust/keys barrier slows the first booking |
| 10 | Chargers $5 → $12, $60 | "Wholesale" of 5 units is off; crowded $12 charger market |

The winner is the only candidate scoring on all five rubric points: a
step-by-step route (buy → clean → photograph → list → sell), an explicit
$25 split (five $5 lamps), buy/sell prices, a checkable $60 target, a
day-1 start, and a dated fallback (day 4, cut to $10) covering all unsold
stock — in 168 characters.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt`. Deterministic: repeated runs are byte-identical.

## Determinism check

```sh
python3 main.py && sha256sum /output/entry.txt
python3 main.py && sha256sum /output/entry.txt
python3 -P -s main.py && sha256sum /output/entry.txt
python3 -P -s main.py && sha256sum /output/entry.txt
```

All four hashes must match. Verified during the build: 2 normal runs +
2 isolated (`-P -s`) runs, byte-identical output, 168 characters.

## License

MIT — see [LICENSE](LICENSE).
