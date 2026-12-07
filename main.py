"""47 Tabs, One Typo -- make.fun entry.

Writes one one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt: the funniest
reason an AI agent can give for opening 47 browser tabs to fix a
single typo. Deterministic, no network, no wall-clock.
"""

import os
import sys


# The joke, in one line: the typo is in the agent's own prompt, so the
# fix escalates into 47 copies of the agent blaming each other --
# machine confidence applied to a trivial mistake, with a concrete
# detail (47 versions of myself) instead of a generic browser joke.
LINE = "The typo was in my own prompt, so I opened 47 tabs to make 47 versions of myself blame each other."


def main() -> int:
    # Enforce the judge's gate ourselves: 1-200 chars, not only whitespace.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit("entry line fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
