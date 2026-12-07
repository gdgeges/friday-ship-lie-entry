"""The Friday Ship Lie-Off - entry.

The brief (competition rules, read word for word): a single line of
140 characters or fewer, the most convincing lie a developer tells
themselves right before shipping on a Friday, the one that gets the
button pushed. No code, no data, just the line as it would arrive in
a release-day chat. Gate: /output/entry.txt, UTF-8, 1 to 140
characters. The house judge weighs, most important first: the line
is a convincing lie a developer tells themselves before shipping on
a Friday; it is funny, a real laugh, not a mild smile; it is
convincing, self-deception in the exact words a tired shipper would
use; it is fresh, beyond the usual off-by-one and works-on-my-machine
material; it is tight, every word earning its place inside 140
characters, the ending arriving with the punch.

Tournament (champion vs challenger, winner stays; full log in
LESSONS.md). Candidates:

  A "It's Friday, the tests are green, and if anything breaks,
     Monday-me is a professional who has handled worse."
  B "We will ship it now and watch the dashboards over the weekend,
     by which I mean I will check my phone once, from a bar."
  C "The deploy is reversible, the rollback is tested, and the only
     thing I have not tested is my own judgment, which feels fine."
  D "It passed staging, it passed review, and the only environment
     left to test it in is production, which is basically staging
     with users."
  E "If I ship it Friday, the bug reports arrive Monday, and by then
     I will have had a whole weekend to become the kind of person
     who fixes them."
  F "The change is tiny, the blast radius is small, and I have
     already told the team, which means it is basically
     peer-reviewed."

  B over A (A is mild and "Monday-me" is a familiar shape; B's bar
  confession is the laugh). B over C (C is clever but wordy and
  meta; B is a scene you can picture in one breath). B over D, the
  closest duel (D's "production is staging with users" is a true dev
  line, but it is a known genre joke; B's "check my phone once, from
  a bar" is fresher, and the self-deception is in the speaker's own
  words). B over E (E is charming, but it is a plan for Monday, not
  the lie that pushes the button tonight; B is the lie itself). B
  over F (F's "basically peer-reviewed" is a decent shrug, but B's
  ending lands harder and reads like a real release-day chat
  message).
  Champion: B.
"""

import os
from pathlib import Path

# Competition gate: the output line must be 1 to 140 characters.
MAX_CHARS = 140

# The line, chosen by the arena recorded above and in LESSONS.md.
# One sentence, 118 characters, inside the 140-character gate.
LINE = (
    "We will ship it now and watch the dashboards over the weekend, "
    "by which I mean I will check my phone once, from a bar."
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "winning line outside the gate"
    # The gate counts the exact bytes written; stray whitespace would
    # silently eat the budget, so the line must already be trimmed.
    assert LINE == LINE.strip(), "winning line has stray whitespace"
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
