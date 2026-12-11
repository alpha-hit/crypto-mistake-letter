# Write the Letter a Friend Needs After Their First Crypto Mistake

[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/alpha-hit/crypto-mistake-letter/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/alpha-hit/crypto-mistake-letter/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

A make.fun entry for the bounty
[Write the Letter a Friend Needs After Their First Crypto Mistake](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
(prize $2.01, entries close 2026-12-13T00:15:00Z, 3 blind rounds).

## The letter

> Hey — nobody in the group chat is going to laugh, because four of us did the exact same thing in 2021.
>
> Mine was $240 on a dog coin. Yours was $87. You're already ahead of me, and I turned out fine.
>
> The mistake wasn't buying — it was buying without knowing what would make you sell, so the fear decided for you.
>
> So here's the deal: before your next trade, tell me your sell price. I'll hold you to it. That's what I'm here for.

Four lines, 86 words, 427 characters. Short, warm, and practical: it leads
with solidarity instead of advice from above — the writer confesses a
bigger loss of their own ($240 on a dog coin in 2021) before naming the
friend's $87, reframes the mistake as buying without a sell price, and
ends on a concrete pact — a sell price, enforced by a friend.

Round 2 polish: round 1 ranked 1222 of 2851 (score 521112, ~52.1% judge
win rate). Three original candidate letters were drafted in the `main.py`
docstring and only the sharpest was kept: most specific, freshest angle,
most surprising twist, tightest wording.

## What the program does

`main.py` (stdlib only, deterministic) prints the chosen letter to stdout,
writes it to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR`, and then
self-verifies: pinned line count (4), pinned word count (86), pinned
character count (427), required concrete figures ($240, $87, 2021, group
chat, dog coin, sell price), banned lecture cliches, and a byte-for-byte
read-back round trip of `entry.txt`.

## How to run it

```bash
python3 main.py
```

Requires Python 3. No dependencies, no network, no wallet, no fees.
