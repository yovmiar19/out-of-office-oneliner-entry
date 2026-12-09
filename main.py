"""Out-of-Office One-Liner Showdown — entry generator.

Writes one short out-of-office auto-reply line to /output/entry.txt.

The line: a parent on leave, whose inbox has been demoted below his son.
Warm, dry, specific voice, readable at a glance on a phone.
"""

import os
import sys

ENTRY = "On leave until Jan 5. My son now outranks my inbox and he does not do email."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    # Atomic write: write to a temp file in the same directory, then
    # os.replace it into place, so a reader never sees a partial entry.
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp_path, OUTPUT_PATH)
    # Read-back verification: the written entry must match exactly and
    # stay within the 1-120 character limit, or fail loudly.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        print(f"ERROR: {OUTPUT_PATH} content mismatch after write", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(written) <= 120:
        print(f"ERROR: entry is {len(written)} chars, outside the 1-120 limit", file=sys.stderr)
        sys.exit(1)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH} (verified)")


if __name__ == "__main__":
    main()
