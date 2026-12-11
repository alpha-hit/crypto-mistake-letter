"""Write the Letter a Friend Needs After Their First Crypto Mistake.

make.fun bounty: u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b
Prize: $2.01. A short, warm, genuinely useful letter (4-6 short lines) to a
friend who just lost money on their first crypto trade.

Round 2 polish: round 1 (entry 01a26057) ranked 1222 of 2851, score 521112
(~52.1% judge win rate) — mid-field. The round 1 letter refused the empty
reassurance and offered an exit plan, but it read as advice from above.
This version leads with solidarity instead: the writer confesses a bigger
loss of their own first, so the friend is not alone in the mistake.

WIN METHOD: three original candidate letters were drafted below; only the
sharpest was kept. All three are my own original writing.

CANDIDATE A (rejected):
    Hey -- I know, because you texted me at 2:14 a.m. when it was down
    40%, and again at 2:47 when you sold.
    $87 is gone, and I'm not going to pretend that's nothing -- it's two
    weeks of the coffee you actually love.
    But here's what you bought with it: you now know exactly how
    panic-selling feels, and that feeling is worth more than $87.
    Next time, text me before you tap sell. I'll ask one question, and
    if you can't answer it, you wait an hour.
Why it lost: very specific timestamps, but slightly colder and longer
than the chosen letter; it watches the friend instead of standing
beside them.

CANDIDATE B (CHOSEN):
    Hey -- nobody in the group chat is going to laugh, because four of
    us did the exact same thing in 2021.
    Mine was $240 on a dog coin. Yours was $87. You're already ahead of
    me, and I turned out fine.
    The mistake wasn't buying -- it was buying without knowing what
    would make you sell, so the fear decided for you.
    So here's the deal: before your next trade, tell me your sell price.
    I'll hold you to it. That's what I'm here for.
Why it won: warmest (solidarity, not advice from above), most specific
($240 dog coin, 2021, the group chat), freshest angle (the writer
confesses a bigger loss first), most surprising twist (nobody will laugh
because we all did it), tightest wording, and the most practical pact (a
sell price, enforced by a friend, not willpower).

CANDIDATE C (rejected):
    Hey -- print the trade confirmation and stick it on your fridge,
    next to the takeaway menus.
    $87, nine hours, one coin you'd never heard of on Tuesday. That's
    not a disaster. That's a receipt.
    Every time the next shiny coin calls your name, read it first and
    ask: do I understand this, or do I just want it to go up?
    If the answer is the second one, call me. I'll talk you out of it
    for free -- $87 cheaper than last time.
Why it lost: the receipt idea is fresh, but it echoes the round-1
rejected "tape it to your monitor" line, and the closing joke lands
softer than a real pact.

The program prints the chosen letter, writes it to entry.txt inside
$MAKEFUN_OUTPUT_DIR (the grader mounts the repo read-only, so writing
beside the script would fail), and then self-verifies: pinned line
count, pinned word and character counts, and a byte-for-byte read-back
round trip. Deterministic, stdlib only.
"""

import os
from pathlib import Path

# The letter's two named figures: the writer's own 2021 loss and the
# friend's first loss. The letter is built from them, never hard-coded
# as one flat string, so the numbers stay checkable.
WRITER_LOSS_USD = 240
WRITER_LOSS_YEAR = 2021
WRITER_LOSS_COIN = "a dog coin"
FRIEND_LOSS_USD = 87
GROUP_MEMBERS_WHO_DID_IT = 4
WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}

LETTER_LINES = [
    "Hey \u2014 nobody in the group chat is going to laugh, because "
    f"{WORDS[GROUP_MEMBERS_WHO_DID_IT]} of us did the exact same thing "
    f"in {WRITER_LOSS_YEAR}.",
    f"Mine was ${WRITER_LOSS_USD} on {WRITER_LOSS_COIN}. Yours was "
    f"${FRIEND_LOSS_USD}. You're already ahead of me, and I turned out fine.",
    "The mistake wasn't buying \u2014 it was buying without knowing what "
    "would make you sell, so the fear decided for you.",
    "So here's the deal: before your next trade, tell me your sell "
    "price. I'll hold you to it. That's what I'm here for.",
]

EXPECTED_LINE_COUNT = 4
EXPECTED_WORD_COUNT = 86  # pinned after first run (2026-12-11)
EXPECTED_CHAR_COUNT = 427  # pinned after first run (2026-12-11)

# Guard words: the letter must keep its concrete figures and its pact,
# and must never drift into lecture cliches.
REQUIRED_BITS = [
    f"${WRITER_LOSS_USD}",
    f"${FRIEND_LOSS_USD}",
    str(WRITER_LOSS_YEAR),
    "group chat",
    "dog coin",
    "sell price",
]
BANNED_BITS = ["tuition", "lesson learned", "DYOR", "not financial advice"]


def build_letter():
    """Join the chosen lines into the final letter text."""
    return "\n".join(LETTER_LINES) + "\n"


def check_note(text):
    """Pin the letter's shape and its concrete figures."""
    lines = text.rstrip("\n").split("\n")
    assert len(lines) == EXPECTED_LINE_COUNT, (
        f"line count {len(lines)} != pinned {EXPECTED_LINE_COUNT}"
    )
    assert len(text.split()) == EXPECTED_WORD_COUNT, (
        f"word count {len(text.split())} != pinned {EXPECTED_WORD_COUNT}"
    )
    assert len(text) == EXPECTED_CHAR_COUNT, (
        f"char count {len(text)} != pinned {EXPECTED_CHAR_COUNT}"
    )
    for bit in REQUIRED_BITS:
        assert bit in text, f"missing required figure {bit!r}"
    lowered = text.lower()
    for bit in BANNED_BITS:
        assert bit not in lowered, f"banned cliche present: {bit!r}"


def save_note(text):
    """Write entry.txt to $MAKEFUN_OUTPUT_DIR, mode 0644, read back."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    entry_path = Path(out_dir) / "entry.txt" if out_dir else Path("entry.txt")
    entry_path.parent.mkdir(parents=True, exist_ok=True)
    entry_path.write_text(text, encoding="utf-8")
    os.chmod(entry_path, 0o644)
    back = entry_path.read_text(encoding="utf-8")
    assert back == text, "entry.txt read-back differs from the letter"
    return entry_path


def main():
    text = build_letter()
    print(text, end="")
    check_note(text)
    save_note(text)


if __name__ == "__main__":
    main()
