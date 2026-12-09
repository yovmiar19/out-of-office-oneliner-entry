"""Out-of-Office One-Liner Showdown — entry generator.

Writes one short out-of-office auto-reply line to /output/entry.txt.

The line: a parent on leave, whose inbox has been demoted below his son.
Warm, dry, specific voice, readable at a glance on a phone.
"""

import os

ENTRY = "On leave until Jan 5. My son now outranks my inbox and he does not do email."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
