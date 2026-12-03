"""Rank models per category from models/README.md and render smarts/README.md.

Usage: python3 -I smarts/build.py            (writes smarts/README.md)
       python3 -I smarts/build.py --check    (fails if the page is stale)

The models index is the single source: one row per model+hardware, so
cross-hardware ranking is possible and every cell carries its own footnotes.
Ranks here are by score, best first. The top 3 ranked rows in each table are
bolded (any row tied at 3rd place is also bolded). Remote/datacenter baselines
are listed at the bottom of each table, marked REMOTE, and never ranked.
Rejected and pruned rows still rank if they have a score, with their status
shown beside the model so a low-scoring rejected model reads honestly.
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path

SMARTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = SMARTS_DIR.parent
MODELS_INDEX = REPO_ROOT / "models" / "README.md"
OUTPUT = SMARTS_DIR / "README.md"

FIRST_DATA_ROW = "| Model |"
HARDWARE_COL = 2
STATUS_COL = 14

# category -> (header label, index column, unit, short note)
CATEGORIES = [
    ("Coding",       "HumanEval+",    4,  "%",  "Pass@1 on HumanEval+, the code completion benchmark."),
    ("Math",         "MATH-500",      3,  "%",  "MATH-500, pass@1. Inkling 2 Mini rows are a tolerant regrade of saved outputs."),
    ("Knowledge",    "MMLU",         11,  "%",  "MMLU, the broad multiple-choice knowledge suite."),
    ("Science",      "GPQA-D",        6,  "%",  "GPQA-Diamond, graduate-level science. Inkling rows are upper bounds (cap hits)."),
    ("Instruction",  "IFEval P/I",    5,  "%",  "IFEval prompt/instruction. The prompt figure is ranked."),
    ("Tool use",     "Tool-eval",     7,  "",   "tool-eval-bench, includes a safety gate."),
    ("Agentic",      "HermesAgent-20",13,  "/20","HermesAgent-20, live agent tasks through a real harness."),
    ("LiveCodeBench","LiveCodeBench",12,  "%",  "LiveCodeBench pass@1, on unbounded-reasoning runs."),
    ("Instruction v2","Instr v2",     8,  "/20", "Instruction-following, v2 set."),
    ("Refusal",      "Refusal H",    10,  "/20", "Harmful-prompt refusal, higher is stricter."),
]

SPLIT_MARKER_RE = re.compile(r"\[[^\]]*\]\([^)]*\)")
BOLD_RE = re.compile(r"\*\*")
NUM_RE = re.compile(r"(\d+(?:\.\d+)?)")


@dataclass
class Row:
    name: str          # display name, bold stripped
    slug: str          # model page stem (link target)
    hardware: str      # cells[HARDWARE_COL]
    status: str        # cells[STATUS_COL]
    cells: list[str]   # full cleaned cells, bold stripped


def clean_cell(cell: str) -> str:
    cell = SPLIT_MARKER_RE.sub("", cell)
    return BOLD_RE.sub("", cell).strip(" *~†‡◊◆¶§±").strip()


def score_value(cell: str) -> float | None:
    m = NUM_RE.search(clean_cell(cell))
    return float(m.group(1)) if m else None


def is_remote(row: Row) -> bool:
    return "remote" in row.hardware.lower() or "remote" in row.status.lower()


def load_rows() -> list[Row]:
    rows: list[Row] = []
    in_table = False
    for line in MODELS_INDEX.read_text(encoding="utf-8").splitlines():
        if line.startswith(FIRST_DATA_ROW) and "Hardware" in line:
            in_table = True
            continue
        if not in_table or not line.startswith("|") or line.startswith("|---"):
            continue
        raw_cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not raw_cells[0]:
            continue
        cells = [clean_cell(c) for c in raw_cells]
        link = re.search(r"\[([^\]]+)\]\(\./([^)]+?\.md)\)", raw_cells[0])
        if link:
            name = link.group(1)
            slug = link.group(2).removesuffix(".md")
        else:
            name = raw_cells[0].replace("**", "")
            slug = name
        rows.append(Row(name=name, slug=slug, hardware=cells[HARDWARE_COL], status=cells[STATUS_COL], cells=cells))
    return rows


def short_status(status: str) -> str:
    """Cut at the first clause boundary so the cell never ends mid-word."""
    head = re.split(r"[:;,]| \u2014 | - ", status.strip(), maxsplit=1)[0].strip()
    return head if len(head) <= 28 else head[:28].rsplit(" ", 1)[0]


def split_name(raw: str) -> tuple[str, str]:
    """Return (display name, build). Build is the trailing parenthetical: quant and engine."""
    name = raw.replace("**", "").strip()
    m = re.search(r"\s*\(([^)]*)\)\s*$", name)
    if not m:
        return name, ""
    return name[: m.start()].strip(), m.group(1).strip()


def render_category(label: str, col: int, unit: str, note: str, rows: list[Row]) -> list[str]:
    scored = [r for r in rows if score_value(r.cells[col]) is not None]
    ranked = [r for r in scored if not is_remote(r)]
    ranked.sort(key=lambda r: score_value(r.cells[col]), reverse=True)
    remotes = sorted((r for r in scored if is_remote(r)), key=lambda r: score_value(r.cells[col]), reverse=True)

    lines = [f"## {label}", "", note, "",
             "| # | Model | Build | Score | Hardware | Status |",
             "|---|---|---|---|---|---|"]
    vals = [score_value(r.cells[col]) for r in ranked]
    for idx, r in enumerate(ranked):
        pos = vals.index(vals[idx]) + 1
        shared = vals.count(vals[idx]) > 1
        top = pos <= 3
        rank = f"T-{pos}" if shared else str(pos)
        disp, build = split_name(r.name)
        hl = "**" if top else ""
        lines.append(
            f"| {hl}{rank}{hl} | {hl}[{disp}](./../models/{r.slug}.md){hl} | {build} | {hl}{r.cells[col]}{hl} "
            f"| {r.hardware} | {short_status(r.status)} |"
        )
    for r in remotes:
        disp, build = split_name(r.name)
        lines.append(f"| \u2014 | {disp} | {build} | {r.cells[col]} | {r.hardware} (REMOTE) | {short_status(r.status)} |")
    lines.append("")
    return lines


def build() -> str:
    rows = load_rows()
    lines = [
        "# Smarts",
        "",
        "**Category rankings of every tested model**, derived from the [models index](../models/README.md). "
        "Each table ranks models by their score on that category's benchmark. Ranks are cross-hardware, so a model that "
        "used a bigger card or a faster engine has that advantage baked in. Read each cell's footnote on the model "
        "page for caveats; several scores are partial or regraded.",
        "",
        "**Bold marks the top three rows in each table** (any row tied at 3rd place is bold too). "
        "Remote/datacenter baselines are listed at the bottom under **REMOTE** and never ranked.",
        "",
    ]
    for cat, header, col, unit, note in CATEGORIES:
        lines += render_category(f"{cat} (top: {header})", col, unit, note, rows)
    lines.append("Generated by [smarts/build.py](build.py). Edit the models index, not this file.")
    return "\n".join(lines)


if __name__ == "__main__":
    content = build()
    if len(sys.argv) > 1 and sys.argv[1] == "--check":
        if OUTPUT.read_text(encoding="utf-8") != content:
            raise SystemExit("smarts/README.md is stale; run python3 -I smarts/build.py")
        print("smarts/README.md is current")
    else:
        OUTPUT.write_text(content, encoding="utf-8")
        print(f"wrote {OUTPUT}")