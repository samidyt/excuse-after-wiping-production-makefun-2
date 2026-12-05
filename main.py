"""The Excuse You Blurt Out After Wiping Production.

make.fun bounty: u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae
"The Excuse You Blurt Out After Wiping Production"

The program writes a single one-line excuse to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line, judged against the published judge brief (most important first):
1. On-subject: a developer's excuse right after deleting the production
   database (delete + staging/prod).
2. Comic surprise: the defense ("I did test it") collapses because the
   test succeeding IS the disaster -- the twist lands in the second
   sentence, somewhere the reader could not see coming.
3. Real blurted voice: a defensive first-second blurt ("I did test
   it..."), spoken, not a written gag.
4. Dev texture: staging, testing, delete -- the trade's own details.
5. Joke complete inside the line; short (66 chars), which helps the
   fewer-bytes tie-break.
"""

import os
import sys

LINE = "I did test it on staging first. The delete worked great there too."


def main() -> int:
    # Gate self-check (mirrors the sealed scorer): UTF-8 text of 1 to
    # 140 characters, not only white space, exactly one line.
    text = LINE.strip()
    if not text or len(text) > 140 or "\n" in text:
        print("entry fails the 1-140 character one-line gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Post-write round-trip check: what landed on disk must be exactly
    # the gated line plus the trailing newline, nothing else.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("entry.txt on disk does not match the gated line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
