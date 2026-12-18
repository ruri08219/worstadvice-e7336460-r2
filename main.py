#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed -- make.fun entry.

Writes one single-line confession to /output/entry.txt.
Stdlib only. Deterministic: the same text on every run.

Judge brief, criteria 1-5 (verbatim from the competition rules):
1. It is one line telling the worst advice the writer ever actually
   followed, and any entry that is not such a line loses to any line on
   the subject.
2. It is genuinely funny, earning a real laugh or wince on first read.
3. It is specific, naming a concrete piece of advice and a hint of the
   damage rather than a vague sentiment like 'trust no one'.
4. It is original, taking a fresh angle that other lines are unlikely
   to have taken.
5. It has punch and rhythm, using very few words to land the joke.

Field check (5,418 entries at build time): the saturated premises are
"fake it till you make it" (166 titles), wedding toasts (146 + 120),
DIY plumbers (104) and reply-all (86). Both candidates below avoid all
of them; the selected one uses a premise that appears once in the
field (auction).
"""

import os
import sys

CANDIDATE_A = (
    "My friend whispered 'just nod, look confident' at the charity "
    "auction \u2014 I now own a $4,200 stuffed peacock named Gerald."
)
# Candidate A (SELECTED): money premise. One scene (a whispered tip at a
# charity auction), the advice quoted, one turn (at an auction a nod IS
# a bid, so following the advice causes the damage), specific cost
# ($4,200), and the punchline in the last word (Gerald). 120 chars.

CANDIDATE_B = (
    "My brother said 'never write passwords down, you'll remember' "
    "\u2014 $800 of Bitcoin sits in a wallet I can see but can't open."
)
# Candidate B: tech premise. Quoted advice, specific cost ($800), punch
# in the last words ("can't open"), 122 chars. REJECTED: the locked-
# crypto-wallet loss is a familiar real-world trope, so it is weaker on
# originality (criterion 4) than the auction turn, and its damage is
# static where Candidate A's damage happens in the scene.

ENTRY = CANDIDATE_A

# Competition gate limits for the entry text.
MAX_CHARS = 140


def validate_entry(text):
    """Validate the selected entry against the competition gate.

    Returns a list of failed-check messages (empty when all pass).
    Checks: 1-140 characters, not only white space, a single line with
    no newline characters, no leading/trailing whitespace, valid
    UTF-8 when encoded, and no control characters other than none.
    """
    failures = []
    char_count = len(text)
    if not 1 <= char_count <= MAX_CHARS:
        failures.append(
            "char-count: entry is %d characters, must be 1-%d"
            % (char_count, MAX_CHARS)
        )
    if not text.strip():
        failures.append("not-only-whitespace: entry is only white space")
    if "\n" in text or "\r" in text:
        failures.append("single-line: entry contains a newline character")
    if text != text.strip():
        failures.append(
            "no-surrounding-whitespace: entry has leading or trailing "
            "whitespace"
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("utf-8: entry does not encode as UTF-8")
    control = [ch for ch in text if ord(ch) < 0x20 or ord(ch) == 0x7F]
    if control:
        failures.append(
            "no-control-chars: entry contains %d control character(s)"
            % len(control)
        )
    return failures


def main(argv):
    failures = validate_entry(ENTRY)
    if failures:
        for failure in failures:
            print("entry gate FAILED: %s" % failure, file=sys.stderr)
        return 1
    if "--check" in argv:
        print(
            "entry gate OK: %d characters, single line, UTF-8"
            % len(ENTRY)
        )
        return 0
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
