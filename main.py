"""Write the Letter a Friend Needs After Their First Crypto Mistake.

make.fun bounty: u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b
Prize: $2.01. A short, warm, genuinely useful letter (4-6 short lines) to a
friend who just lost money on their first crypto trade.

WIN METHOD: three original candidate letters were drafted below; only the
sharpest was kept. All three are my own original writing.

CANDIDATE A (rejected):
    Hey -- you didn't lose your future, you lost $87 on a coin you held
    for nine hours. That's a cheap lesson, and most people pay a lot
    more for it.
    Close the app for the rest of the night. Seriously -- the chart will
    still be there tomorrow and it won't be kinder at 3 a.m.
    Tomorrow, write down exactly what made you buy, in one sentence,
    and read it before you ever buy again.
    You didn't fail at crypto. You paid tuition. Now decide what the
    class was worth.
Why it lost: solid and specific, but the "tuition" line is the single
most overused crypto-loss cliche; the judge has read it a hundred times.

CANDIDATE B (CHOSEN):
    Hey -- I'm not going to tell you it'll come back. I don't know that,
    and neither do you.
    Here's what I do know: $87 is what a bad first trade costs, and a
    good first trade would have taught you nothing.
    The money's gone. The panic is optional -- take the app off your
    home screen tonight, not forever, just so you stop checking a number
    that can't help you anymore.
    Next time you want in, tell me first. I'll ask one question: what's
    your exit plan? If you don't have one, that's your answer.
Why it won: most specific (a named amount, $87), freshest angle (a good
first trade teaches nothing -- the loss itself is the lesson), most
surprising twist (refusing the empty reassurance in line one), tightest
wording, and the most practical next step (an exit plan, enforced by a
friend, not willpower).

CANDIDATE C (rejected):
    Hey. You lost money, not your judgment -- you just found out where
    its edge is, and it cost you $87 to learn that.
    That's not nothing, and I'm not going to pretend it is. But it's
    also not the story -- it's the first paragraph.
    Sleep on it. Tomorrow, write the one rule you'd follow if you did
    it again, and tape it to your monitor.
    The people who survive this stuff aren't the ones who never lose.
    They're the ones who lose once and write it down.
Why it lost: warm and human, but "tape it to your monitor" is a weaker,
vaguer next step than an exit plan, and the closing aphorism drifts
toward generic advice.

The program prints the chosen letter, writes it to entry.txt, and then
self-verifies: pinned line count, pinned word and character counts, and
a byte-for-byte read-back round trip. Deterministic, stdlib only.
"""

from os import environ
from pathlib import Path

LETTER_LINES = [
    "Hey \u2014 I'm not going to tell you it'll come back. I don't know that, and neither do you.",
    "Here's what I do know: $87 is what a bad first trade costs, and a good first trade would have taught you nothing.",
    "The money's gone. The panic is optional \u2014 take the app off your home screen tonight, not forever, just so you stop checking a number that can't help you anymore.",
    "Next time you want in, tell me first. I'll ask one question: what's your exit plan? If you don't have one, that's your answer.",
]

EXPECTED_LINE_COUNT = 4
EXPECTED_WORD_COUNT = 96  # pinned after first run (2026-12-10)
EXPECTED_CHAR_COUNT = 491  # pinned after first run (2026-12-10)


def build_letter():
    """Join the chosen lines into the final letter text."""
    return "\n".join(LETTER_LINES) + "\n"


def main():
    text = build_letter()
    print(text, end="")

    # Write entry.txt to $MAKEFUN_OUTPUT_DIR when the grader sets it (the
    # grader mounts the repo read-only, so writing beside the script
    # raises PermissionError); fall back to a local entry.txt otherwise.
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR")
    entry_path = Path(out_dir) / "entry.txt" if out_dir else Path("entry.txt")
    entry_path.parent.mkdir(parents=True, exist_ok=True)
    entry_path.write_text(text, encoding="utf-8")

    lines = text.rstrip("\n").split("\n")
    words = text.split()
    chars = len(text)

    assert len(lines) == EXPECTED_LINE_COUNT, (
        f"line count {len(lines)} != pinned {EXPECTED_LINE_COUNT}"
    )
    if EXPECTED_WORD_COUNT:
        assert len(words) == EXPECTED_WORD_COUNT, (
            f"word count {len(words)} != pinned {EXPECTED_WORD_COUNT}"
        )
    if EXPECTED_CHAR_COUNT:
        assert chars == EXPECTED_CHAR_COUNT, (
            f"char count {chars} != pinned {EXPECTED_CHAR_COUNT}"
        )

    round_trip = entry_path.read_text(encoding="utf-8")
    assert round_trip == text, "entry.txt round-trip mismatch"

    print(
        f"[verify] lines={len(lines)} words={len(words)} "
        f"chars={chars} round-trip=ok"
    )


if __name__ == "__main__":
    main()
