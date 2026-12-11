#!/usr/bin/env python3
"""Compare number tokens between an old page and its rebuilt page.

Usage: python3 -I src/audit.py OLD.md NEW.md

Missing = in OLD, not in NEW (data possibly lost; must be justified).
Added   = in NEW, not in OLD (a number that was not in the source; must be zero).
Link targets and anchors are ignored. Tokens compare as strings after comma removal.
"""
import re
import sys
from collections import Counter
from pathlib import Path

TOKEN = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")


def tokens(text):
    text = re.sub(r"\]\([^)]*\)", "]", text)          # drop link targets
    text = re.sub(r"https?://\S+", " ", text)          # drop bare URLs
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"^\[\^[\w-]+\]:", " ", text, flags=re.M)
    text = re.sub(r"\[\^[\w-]+\]", " ", text)          # footnote markers
    out = Counter()
    for m in TOKEN.finditer(text):
        out[m.group(0).rstrip(",").replace(",", "")] += 1
    return out


def main(old, new):
    a, b = tokens(Path(old).read_text(encoding="utf-8")), tokens(Path(new).read_text(encoding="utf-8"))
    missing = sorted(set(a) - set(b), key=lambda x: float(x))
    added = sorted(set(b) - set(a), key=lambda x: float(x))
    print(f"old distinct numbers {len(a)}, new {len(b)}")
    print(f"MISSING from new ({len(missing)}): {' '.join(missing)}")
    print(f"ADDED in new ({len(added)}): {' '.join(added)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
