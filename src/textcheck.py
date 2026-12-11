#!/usr/bin/env python3
"""Word-level lossless check: python3 -I src/textcheck.py OLD.md NEW.md

Every table cell and every prose line in OLD must appear in NEW after normalising
footnote markers, em dashes, bold markers and whitespace. Prints what is missing.
Standing blocks (generated rank tables) and footnote anchors are compared by the numbers audit.
"""
import re
import sys
from pathlib import Path


# Replaced by data/hardware.yaml (standard machine rows) and renamed headings; checked by the numbers audit.
SKIP = {"Field", "Value", "Property", "Detail", "Setup details", "Timing", "Timing & Speed", "Battery results", "Spec", "Hardware", "Notes", "TL;DR",
        "[rtx-3090 README](../hardware/rtx-3090/README.md#system)", "NVIDIA GeForce RTX 3090 24 GB (power-limited to 300 W)",
        "2× NVIDIA GeForce RTX 3080 20 GB (power-limited to 275 W)"}


def norm(s):
    s = re.sub(r"\[([^\]\[]{1,3})\]\(#fn-[\w-]+\)", "", s)
    s = re.sub(r"\[\^[\w-]+\]", "", s)
    s = re.sub(r": —$", ": n/a", s.replace(" — ", ", "), flags=re.M).replace("\\|", "|")
    s = re.sub(r"[*_`]", "", s)
    return re.sub(r"\s+", " ", s).strip(" .")


def units(text):
    text = re.sub(r"<!-- standing:start.*?<!-- standing:end -->", "", text, flags=re.S)
    out = []
    for ln in text.splitlines():
        if ln.startswith("<") or ln.strip() in ("", "---") or re.match(r"^\|[-:| ]+\|$", ln):
            continue
        if ln.startswith("|"):
            out += [c for c in re.split(r"(?<!\\)\|", ln.strip().strip("|"))]
        elif ln.startswith("#"):
            out.append(re.sub(r"\s*\[(kept|rejected|experimental|baseline|engine comparison)[^\]]*\]$", "", ln.lstrip("# ")))
        else:
            for part in re.split(r"\s[|·]\s(?=\*\*[^*]+?:\*\*)", ln):
                m = re.match(r"^\*\*([^*]+?):\*\*\s*(.*)$", part)
                out += [m.group(1), m.group(2)] if m else [part]
    return [n for n in (norm(u) for u in out) if n and n not in SKIP]


def main(old, new):
    new_n = norm(Path(new).read_text(encoding="utf-8"))
    new_n = re.sub(r"\s*\|\s*", " | ", new_n)
    miss = [u for u in units(Path(old).read_text(encoding="utf-8")) if u not in new_n and re.sub(r"\s*\|\s*", " | ", u) not in new_n]
    for m in miss:
        print("MISSING:", m[:200])
    print(f"{Path(new).name}: {len(miss)} missing")
    return len(miss)


if __name__ == "__main__":
    sys.exit(1 if main(*sys.argv[1:3]) else 0)
