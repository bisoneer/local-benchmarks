"""Rewrite wide tables on legacy model pages and hardware test pages as narrow ones. Lossless: every cell is kept.

Usage: python3 -I src/narrow_pages.py [slug ...]   (default: every models/*.md that is not generated from data/models/)

- "Tested on" (Hardware | GPU | CPU | RAM | OS | Setup details) becomes one Field | Value table per machine, RTX 3090 first.
- Any other table wider than four columns becomes one block per row: a bold label, then one bullet per column.
Pages built from data/models/*.yaml are skipped. Re-running is a no-op.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIVIDER = re.compile(r"^\|[\s:|-]+\|$")
MAX_COLS = 4


def cells(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def machine_first(rows):
    return sorted(rows, key=lambda r: 0 if "3090" in r[0] else 1)


def tested_on(header, rows):
    out = []
    for r in machine_first(rows):
        out += [f"### {r[0]}", "", "| Field | Value |", "|---|---|"]
        out += [f"| {h} | {v} |" for h, v in zip(header[1:], r[1:])]
        out.append("")
    return out[:-1]


def unpivot(header, rows):
    out = []
    for r in rows:
        out.append(f"**{r[0].replace('**', '')}**")
        out.append("")
        out += [f"- {h}: {v}" for h, v in zip(header[1:], r[1:])]
        out.append("")
    return out[:-1]


def convert(text):
    lines = text.split("\n")
    out, i = [], 0
    while i < len(lines):
        if lines[i].startswith("|") and i + 1 < len(lines) and DIVIDER.match(lines[i + 1]):
            header = cells(lines[i])
            j = i + 2
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            rows = [cells(l) for l in lines[i + 2:j]]
            if len(header) > MAX_COLS:
                out += tested_on(header, rows) if header[0] == "Hardware" else unpivot(header, rows)
                i = j
                continue
        out.append(lines[i])
        i += 1
    return "\n".join(out)


def merge(header, rows, a, b):
    """Join column b into column a as 'A (B)'. Header and every cell keep both values."""
    def join(x, y):
        return f"{x} ({y})" if y else x
    new_header = header[:a] + [join(header[a], header[b])] + header[a + 1:b] + header[b + 1:]
    new_rows = [r[:a] + [join(r[a], r[b])] + r[a + 1:b] + r[b + 1:] for r in rows]
    return new_header, new_rows


def stack_pairs(header, rows):
    """'Subject | Score | | Subject | Score' becomes one two-column table."""
    left = [r[:2] for r in rows]
    right = [r[3:5] for r in rows if any(r[3:5])]
    return header[:2], left + right


def narrow_table(header, rows):
    """Return (header, rows) with at most MAX_COLS columns, or None to unpivot into blocks."""
    if header == ["Subject", "Score", "", "Subject", "Score"]:
        return stack_pairs(header, rows)
    if header[0] == "Model" and "Origin" in header[1]:
        header, rows = merge(header, rows, 0, 1)
    if "Scenarios" in header and len(header) > MAX_COLS:
        return None
    if header[0].startswith("Depth"):
        header, rows = merge(header, rows, 2, 3) if len(header) > MAX_COLS else (header, rows)
        header, rows = merge(header, rows, 0, 1) if len(header) > MAX_COLS else (header, rows)
    while len(header) > MAX_COLS:
        header, rows = merge(header, rows, len(header) - 2, len(header) - 1) if header[0] != "Model" else merge(header, rows, 1, 2)
    return header, rows


def convert_test(text):
    lines = text.split("\n")
    out, i = [], 0
    while i < len(lines):
        if lines[i].startswith("|") and i + 1 < len(lines) and DIVIDER.match(lines[i + 1]):
            header = cells(lines[i])
            j = i + 2
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            rows = [cells(l) for l in lines[i + 2:j]]
            if len(header) > MAX_COLS:
                done = narrow_table(header, rows)
                if done is None:
                    out += unpivot(header, rows)
                else:
                    h, r = done
                    out += ["| " + " | ".join(h) + " |", "|" + "---|" * len(h)] + ["| " + " | ".join(x) + " |" for x in r]
                i = j
                continue
        out.append(lines[i])
        i += 1
    return "\n".join(out)


def targets(args):
    generated = {p.stem for p in (ROOT / "data" / "models").glob("*.yaml")}
    names = args or [p.stem for p in sorted((ROOT / "models").glob("*.md")) if p.stem != "README"]
    return [ROOT / "models" / f"{n}.md" for n in names if n not in generated]


if __name__ == "__main__":
    if args_tests := [p for p in (ROOT / "hardware").glob("*/test/*.md")]:
        done = []
        for page in sorted(args_tests):
            old = page.read_text(encoding="utf-8")
            new = convert_test(old)
            if new != old:
                page.write_text(new, encoding="utf-8")
                done.append(str(page.relative_to(ROOT)))
        print(len(done), "test pages narrowed")
    changed = []
    for page in targets(sys.argv[1:]):
        old = page.read_text(encoding="utf-8")
        new = convert(old)
        if new != old:
            page.write_text(new, encoding="utf-8")
            changed.append(page.stem)
    print(len(changed), "pages narrowed")
