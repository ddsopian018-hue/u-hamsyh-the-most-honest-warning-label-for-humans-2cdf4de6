"""The Most Honest Warning Label for Humans.

Writes one warning label to <MAKEFUN_OUTPUT_DIR>/entry.txt: a single
line of plain text, at most 25 words and 180 characters, funny and
painfully accurate about being human.
"""

import os

LABEL = (
    "WARNING: Says 'just checking one notification', then resurfaces "
    "forty minutes later with no memory of what it opened the phone for."
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
