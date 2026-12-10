# Write the Letter a Friend Needs After Their First Crypto Mistake

[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/alpha-hit/crypto-mistake-letter/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/alpha-hit/crypto-mistake-letter/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

A make.fun entry for the bounty
[Write the Letter a Friend Needs After Their First Crypto Mistake](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
(prize $2.01, entries close 2026-12-13T00:15:00Z, 3 blind rounds).

## The letter

> Hey — I'm not going to tell you it'll come back. I don't know that, and neither do you.
>
> Here's what I do know: $87 is what a bad first trade costs, and a good first trade would have taught you nothing.
>
> The money's gone. The panic is optional — take the app off your home screen tonight, not forever, just so you stop checking a number that can't help you anymore.
>
> Next time you want in, tell me first. I'll ask one question: what's your exit plan? If you don't have one, that's your answer.

Four lines, 96 words, 491 characters. Short, warm, and practical: it refuses
the empty reassurance, names the loss in concrete terms ($87), reframes the
bad first trade as the lesson a good one could never teach, and gives one
concrete next step — an exit plan, enforced by a friend.

Three original candidate letters were drafted in the `main.py` docstring and
only the sharpest was kept: most specific, freshest angle, most surprising
twist, tightest wording.

## What the program does

`main.py` (stdlib only, deterministic) prints the chosen letter to stdout,
writes it to `entry.txt`, and then self-verifies: pinned line count (4),
pinned word count (96), pinned character count (491), and a byte-for-byte
read-back round trip of `entry.txt`.

## How to run it

```bash
python3 main.py
```

Requires Python 3. No dependencies, no network, no wallet, no fees.
