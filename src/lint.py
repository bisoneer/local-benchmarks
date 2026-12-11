#!/usr/bin/env python3
"""Content lint for published pages. Usage: python3 -I src/lint.py. Exit 1 on any hit.

Catches what review kept finding by hand: stale run-state wording, run dates,
banned mentions, storage details, dead footnote markers, orphaned footnotes.
"""
import glob
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = [p for pat in ("models/*.md", "hardware/**/*.md", "smarts/*.md", "speed/*.md", "README.md")
         for p in ROOT.glob(pat)]

RULES = [
    ("stale run state", re.compile(r"in progress|still running|not scored yet|no score yet|rerun pending|at publish time|when this was published", re.I)),
    ("banned mention", re.compile(r"comfy ?ui", re.I)),
    ("run date", re.compile(r"\b20\d\d-\d\d-\d\d\b")),
    ("storage detail", re.compile(r"/mnt/(?:data|models|model-archive|archive)\b|\bNVMe\b|\bHDD\b", re.I)),
    ("footnote pointer", re.compile(r"see footnote", re.I)),
    ("malformed link", re.compile(r"\[[^\]\[]*[a-z]\.\./[^ )]*\.md\)")),
]


def main():
    bad = 0
    text = {p: p.read_text(encoding="utf-8") for p in PAGES}
    for p, t in text.items():
        rel = p.relative_to(ROOT)
        nocode = re.sub(r"```.*?```", lambda m: re.sub(r"[^\n]", " ", m.group(0)), t, flags=re.S)
        for name, rx in RULES:
            for m in rx.finditer(nocode if name == "storage detail" else t):
                if name == "malformed link" and "](" in t[max(0, m.start() - 1):m.end()]:
                    continue
                line = t.count("\n", 0, m.start()) + 1
                print(f"{name}: {rel}:{line}: {m.group(0)[:60]}")
                bad += 1
    # footnote ids defined on a page must be linked from some page
    for p, t in text.items():
        for fid in re.findall(r'<a id="(fn-[\w-]+)"', t):
            linked = any(re.search(r"#" + re.escape(fid) + r"\b", u) for q, u in text.items() if q != p) or \
                re.search(r"\]\(#" + re.escape(fid) + r"\)", t)
            if not linked:
                print(f"orphaned footnote: {p.relative_to(ROOT)}: {fid}")
                bad += 1
        # markers pointing at a footnote id the page does not define
        for fid in set(re.findall(r"\]\(#(fn-[\w-]+)\)", t)):
            if f'id="{fid}"' not in t:
                print(f"dead footnote marker: {p.relative_to(ROOT)}: {fid}")
                bad += 1
    print("lint:", "clean" if not bad else f"{bad} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
