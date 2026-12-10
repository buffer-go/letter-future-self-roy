#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one letter to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt): a letter from the writer to their own future self
about a single crypto lesson — write the reason down before you buy,
because the reason never changed, only the price did. Standard
library only.
"""

import os
import sys

LETTER = (
    "Dear future me,\n"
    "\n"
    "In March, a client paid me in ETH. The bank would have taken five days "
    "and a fee; it landed in four minutes. I bought more because it worked — "
    "for once, money did what money is supposed to do.\n"
    "\n"
    "In June, a red week and a loud group chat scared me, and I sold it all "
    "at a loss. Three weeks later it was back above what I paid.\n"
    "\n"
    "The reason never changed. Only the price did.\n"
    "\n"
    "So write the reason down before you buy. And when fear comes, read "
    "the reason, not the chart.\n"
    "\n"
    "— Me"
)

# Why this letter: one specific moment (a freelance payment landing in
# four minutes vs the bank's five days), one plain cost (sold at a loss
# in a red week, recovered three weeks later), one thing to hold on to
# (read the reason, not the chart). It is a letter — address, memory,
# closing — not an essay or a list of tips, and not a stock warning
# about volatility or never investing more than you can afford to lose.
# (Mode 12: no Muse draft on this bounty in #draft-laporan; field scan
# of all 2,424 live titles 10 Dec 14:20 WIB — 0 hits for "read the
# reason", "four minutes", "five days", "freelance", "write the reason";
# saturated angles avoided: sold 153, 2/3 a.m. 187, panic/fear 102,
# chart/candle 48, seed phrase 34.)


def main() -> int:
    text = LETTER.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if not text.startswith("Dear future me,"):
        print("entry must open as a letter to the future self", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 500:
        print(f"entry is {len(text)} chars, must be 1-500", file=sys.stderr)
        return 1
    text.encode("utf-8")  # must be valid UTF-8
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
