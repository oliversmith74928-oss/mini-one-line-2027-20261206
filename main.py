"""One Line, 2027 - make.fun Text Mini entry.

Writes a single sharp sentence predicting something specific about
Bitcoin in 2027 to entry.txt inside MAKEFUN_OUTPUT_DIR.

Grounding: Bitcoin crashed ~28% in four days in December 2026
(Dec 2 ~$59,633 to Dec 6 ~$43,000, with a Dec 5 sweep low of
$40,833). The entry calls the recovery: above $150,000 before
2027 ends, with the December sellers left explaining themselves.

Python standard library only. Deterministic: the output is fixed
text, so repeated runs produce byte-identical files.
"""

import os
import sys

ENTRY = (
    "Bitcoin will trade above $150,000 before 2027 ends, and everyone "
    "who panic-sold the December $40,833 low will spend the year "
    "explaining why they sold the dip of the decade."
)


def is_single_sentence(text):
    """True when text is exactly one sentence: one terminal period,
    no internal sentence break, and no other sentence-ending mark."""
    if not text.endswith("."):
        return False
    body = text[:-1]
    if ". " in body or "!" in body or "?" in body:
        return False
    return True


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        print("entry is %d chars, must be 1-200" % len(text), file=sys.stderr)
        return 1
    if not is_single_sentence(text):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
