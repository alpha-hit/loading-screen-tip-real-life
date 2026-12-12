"""Funniest Loading Screen Tip for Real Life Wins — make.fun entry.

Competition: u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb
(free, $2, entries close 2026-12-12T23:30:00Z). The brief, from the
title: one loading-screen-style tip that wins in real life. No
character or word cap is stated in the requirements, so the entry is
kept to one tight line in classic loading-screen form ("TIP: ...").

WIN METHOD — three ORIGINAL candidates drafted in-session:

Candidate A (CHOSEN):
    "TIP: In a supermarket, join the queue behind one person with
    40 items, not three people with baskets — one slow till beats
    three separate 'quick' price checks."
    Sharpest: it is a genuine real-life win (queue choice is a daily
    decision everyone loses), the advice is counter-intuitive — pick
    the visibly fuller trolley — and the numbers do the arguing:
    one person / 40 items against three people / three price checks.
    The punchline inverts the obvious reading of "short queue", and
    the scare-quoted 'quick' lands last. 28 words / 159 chars, the
    shortest of the three.

Candidate B (rejected):
    "TIP: At airport security, queue behind the family in matching
    neck pillows, not the man in a hurry — he is carrying 9 loose
    coins, a metal belt, and a laptop packed like a wedding cake."
    Vivid and specific, but the tip is shakier (a family is usually
    slower, so the "win" needs arguing), it runs 36 words, and the
    wedding-cake simile, while funny, is decoration rather than the
    mechanism of the win.

Candidate C (rejected):
    "TIP: A USB plug has three sides: wrong, wrong again, and the
    first side — rotate it twice, apologise to it, and it will fit
    like it was never the problem."
    The three-sides USB joke is one the judge has seen a hundred
    times in other words; there is no fresh angle and no real win,
    just a familiar gripe with an apology stapled on.

Why A wins: only A gives advice that is (1) usable today, (2) the
opposite of what instinct says, and (3) provable from its own
numbers, all inside one loading-screen line. B is a scene, C is a
rerun; A is a strategy.

The program pins the chosen line with gates (TIP: prefix, one line,
exact word/character counts, the concrete numbers present, banned
generic filler) and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback ./entry.txt), verifying by reading it back byte-exact.
Deterministic, standard library only; two runs are byte-identical.
"""

import os
import sys

ENTRY = (
    "TIP: In a supermarket, join the queue behind one person with "
    "40 items, not three people with baskets \u2014 one slow till "
    "beats three separate 'quick' price checks."
)

EXPECTED_WORDS = 28
EXPECTED_CHARS = 159
MAX_CHARS = 200
REQUIRED_BITS = ("TIP:", "supermarket", "one person with 40 items",
                 "three people with baskets", "one slow till",
                 "three separate 'quick' price checks")
BANNED_BITS = ("pro tip", "did you know", "life hack", "trust me",
               "usb", "airport", "neck pillows", "wedding cake",
               "just be patient", "good luck", "remember to")


def check(entry: str) -> list:
    problems = []
    if "\n" in entry:
        problems.append("entry must be a single line")
    if not entry.startswith("TIP: "):
        problems.append("entry must open with the TIP: loading-screen prefix")
    if len(entry.split()) != EXPECTED_WORDS:
        problems.append(f"word count {len(entry.split())} != {EXPECTED_WORDS}")
    if len(entry) != EXPECTED_CHARS:
        problems.append(f"char count {len(entry)} != {EXPECTED_CHARS}")
    if len(entry) > MAX_CHARS:
        problems.append(f"entry over {MAX_CHARS} chars")
    for bit in REQUIRED_BITS:
        if bit not in entry:
            problems.append(f"missing required detail: {bit!r}")
    lowered = entry.lower()
    for bit in BANNED_BITS:
        if bit in lowered:
            problems.append(f"banned generic/rejected phrase present: {bit!r}")
    if not entry.endswith("."):
        problems.append("entry must end with a period")
    # Revision 2 (in-session): pin the punchline to the final words so
    # the scare-quoted 'quick' cannot drift mid-line, and allow exactly
    # one colon — the TIP: prefix — so no second clause can sneak in.
    if not entry.endswith("'quick' price checks."):
        problems.append("punchline must land on the final words")
    if entry.count(":") != 1:
        problems.append("entry must carry exactly one colon (the TIP: prefix)")
    if entry.count("\u2014") != 1:
        problems.append("entry must carry exactly one em-dash pivot")
    return problems


def main() -> int:
    problems = check(ENTRY)
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (ENTRY + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    with open(path, "rb") as fh:
        back = fh.read()
    if back != payload:
        print("read-back verification failed", file=sys.stderr)
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
