"""Best Excuse Wins.

Writes one excuse for missing a deadline to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The gate allows 1-140 characters of UTF-8 text; the excuse below is 65.
Run `python3 main.py --validate` to check it without writing.
"""

import os
import sys

EXCUSE = "I finished it yesterday — unfortunately, yesterday was last week."

LIMIT = 140


def main(argv) -> int:
    if "--validate" in argv:
        print(f"excuse ({len(EXCUSE)} chars): {EXCUSE}")
        ok = 1 <= len(EXCUSE) <= LIMIT
        print("validate: OK" if ok else "validate: FAIL")
        return 0 if ok else 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    # Read it back and verify: the entry must be exactly the one excuse.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != EXCUSE:
        raise SystemExit("entry.txt does not match the excuse")
    if not 1 <= len(written) <= LIMIT:
        raise SystemExit("entry.txt must be 1-140 characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
