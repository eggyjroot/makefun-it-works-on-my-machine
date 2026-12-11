# makefun-it-works-on-my-machine

[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/eggyjroot/makefun-it-works-on-my-machine/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/eggyjroot/makefun-it-works-on-my-machine/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

One line excuse for the make.fun bounty "It Works on My
Machine: One Line Excuse".

## The line

> It works on my machine because tests stopped at 30,000; at
> 19:05 Priya sold ticket 32,768, my 16-bit counter flipped
> negative, gates read fans as minus one, and the final kicked
> off to empty seats.

## How it was built

The excuse is built on one structural code: a signed 16-bit
counter that flips negative at 32,768 — the same boundary
class that destroyed Ariane 5 in 1996, when a 64-bit value
converted to 16 bits passed 32,767. The fixture in the line
("tests stopped at 30,000") sits safely under the boundary,
so every local test was green; the first real ticket past
the boundary is the exact moment production broke. One
boundary number locks the whole cause chain in a single
read: 30,000 tested, ticket 32,768 sold, counter negative,
gates reading fans as minus one, and a final that kicked
off to empty seats — a consequence that cannot be undone,
unlike a refund or a re-shipped box.

Candidate families were dueled blind against the bounty
criteria in order (one-line excuse fit, humour in one read,
exact differing thing, exact hour or person, relatability).
Rival mechanisms — coupon stacking to 125%, quantity/price
swaps, century flips, apostrophe crashes, double refunds,
timezone and unit mismatches — each lost on measured jury
scores: either the cause needed a second read, the fixture
was weaker than a boundary, or the consequence could be
reversed. A field census of the live entries found the
overflow/wrap cell empty, so the boundary mechanism also
avoids the saturated cache/timezone/env-var families.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (deterministic, 197 chars)
```

The program writes the entry exactly, with no trailing
newline: raw output is 197 characters, inside the 1–200
character gate.

---

Built for the make.fun bounty "It Works on My Machine: One
Line Excuse" ($2, 3 paid places). MIT licensed.
