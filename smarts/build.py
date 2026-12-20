"""Rank models per category from data/index.yaml and render smarts/README.md.

Usage: python3 -I smarts/build.py            (writes smarts/README.md)
       python3 -I smarts/build.py --check    (fails if the page is stale)

The models index is the single source: one row per model+hardware, so
cross-hardware ranking is possible and every cell carries its own footnotes.
Ranks here are by score, best first. Rows tied on score share a T- rank and are\nordered fastest decode first. The top 3 ranked rows in each table are
bolded (any row tied at 3rd place is also bolded). Remote/datacenter baselines
are listed at the bottom of each table, marked REMOTE, and never ranked.
Rejected and pruned rows still rank if they have a score. Each row carries its
prefill and decode tok/s from speed/speed.csv, or an em dash if unmeasured.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from dataclasses import dataclass
from pathlib import Path

SMARTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = SMARTS_DIR.parent
INDEX_DATA = REPO_ROOT / "src" / "index_data.py"
OUTPUT = SMARTS_DIR / "README.md"

SPEED_BUILD = REPO_ROOT / "speed" / "build.py"
PREFILL_DEPTH_TOKENS = 32768

# Which prefill config stands for a model when speed.csv holds several at 32K depth.
# Each entry is the config the model page treats as its default serve.
DEFAULT_PREFILL_CONFIG = {
    "gsq-rco-iq3_s-mtp": "baseline",
    "inkling-2-mini-maya": "240K window",
    "inkling-2-mini-fitq": "256K window",
}

FOOTNOTE_RE = re.compile(r"\[([^\]]*)\]\(([^)]*#fn-[^)]*)\)")
HARDWARE_COL = 2
STATUS_COL = 14

# category -> (header label, index column, unit, short note)
CATEGORIES = [
    ("Coding",       "HumanEval+",    4,  "%",  "Pass@1 on HumanEval+, the code completion benchmark."),
    ("Math",         "MATH-500",      3,  "%",  "MATH-500, pass@1. Inkling 2 Mini rows are a tolerant regrade of saved outputs. The Muse-Glimmer 1.5 row is scored by the tolerant reader."),
    ("Knowledge",    "MMLU",         11,  "%",  "MMLU, the broad multiple-choice knowledge suite."),
    ("Science",      "GPQA-D",        6,  "%",  "GPQA-Diamond, graduate-level science. Inkling rows and the Muse-Glimmer 1.5 row are upper bounds (cap hits). Muse-Glimmer 1.5 scores the 154 of 198 items that returned an answer, and 44 hit the cap (144/198 = 72.7% if those count wrong)."),
    ("Instruction",  "IFEval P/I",    5,  "%",  "IFEval prompt/instruction. The prompt figure is ranked."),
    ("Tool use",     "Tool-eval",     7,  "",   "tool-eval-bench, includes a safety gate."),
    ("Agentic",      "HermesAgent-20",13,  "/20","HermesAgent-20, live agent tasks through a real harness."),
    ("LiveCodeBench","LiveCodeBench",12,  "%",  "LiveCodeBench pass@1, on unbounded-reasoning runs. The Inkling 2 Mini row is an upper bound: it scores the 88 of 175 problems that produced code, and 87 hit the token cap with no code (80/175 = 45.7% if those count wrong). The Muse-Glimmer 1.5 row is also scored-only: 153 of the 172 problems that returned code, 3 hit the cap with no code (153/175 = 87.4% if those count wrong)."),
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
    raw: list[str]     # the same cells as written in data/index.yaml, footnote links kept


def clean_cell(cell: str) -> str:
    cell = SPLIT_MARKER_RE.sub("", cell)
    return BOLD_RE.sub("", cell).strip(" *~†‡◊◆¶§±").strip()


def score_value(cell: str) -> float | None:
    m = NUM_RE.search(clean_cell(cell))
    return float(m.group(1)) if m else None


def is_remote(row: Row) -> bool:
    return "remote" in row.hardware.lower() or "remote" in row.status.lower()


def load_rows() -> list[Row]:
    spec = importlib.util.spec_from_file_location("index_data", INDEX_DATA)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    rows: list[Row] = []
    for entry in module.rows():
        raw_cells = [c.strip() for c in module.cells(entry)]
        cells = [clean_cell(c) for c in raw_cells]
        link = re.search(r"\[([^\]]+)\]\(\./([^)]+?\.md)\)", raw_cells[0])
        if link:
            name = link.group(1)
            slug = link.group(2).removesuffix(".md")
        else:
            name = raw_cells[0].replace("**", "")
            slug = name
        rows.append(Row(name=name, slug=slug, hardware=cells[HARDWARE_COL], status=cells[STATUS_COL], cells=cells, raw=raw_cells))
    return rows


def score_cell(row: Row, col: int) -> str:
    """The cleaned score plus any footnote marks, kept as links so caveats stay one click away."""
    marks = " ".join(f"[{m.group(1)}]({m.group(2)})" for m in FOOTNOTE_RE.finditer(row.raw[col]))
    return f"{row.cells[col]} {marks}".strip()


def load_speed():
    """Import speed/build.py so speed.csv stays the single source of speed numbers."""
    spec = importlib.util.spec_from_file_location("speed_build", SPEED_BUILD)
    module = importlib.util.module_from_spec(spec)
    sys.modules["speed_build"] = module
    spec.loader.exec_module(module)
    return module


def speed_cells(row: Row, speed, measurements) -> tuple[str, str]:
    """Return (prefill, decode) tok/s cells for a row, or an em dash where nothing was measured."""
    dash = "\u2014"
    hw_key = next((k for k, v in speed.HARDWARE.items() if v["index_label"] == row.hardware), None)
    mine = [m for m in measurements if m.model_key == row.slug and m.hardware == hw_key]
    decode = [m for m in mine if m.metric == speed.METRIC_DECODE and m.depth_tokens is None]
    prefill = [m for m in mine if m.metric == speed.METRIC_PREFILL and m.depth_tokens == PREFILL_DEPTH_TOKENS]
    want = DEFAULT_PREFILL_CONFIG.get(row.slug)
    if want:
        prefill = [m for m in prefill if m.config == want]
    if len(prefill) > 1:
        raise ValueError(f"{row.slug}: {len(prefill)} prefill rows at 32K; add it to DEFAULT_PREFILL_CONFIG")
    if len(decode) > 1:
        raise ValueError(f"{row.slug}: {len(decode)} headline decode rows")
    decode_cell = speed.format_range(decode[0]) if decode else dash
    if not decode and want:
        deep = [m for m in mine if m.metric == speed.METRIC_DECODE and m.depth_tokens == PREFILL_DEPTH_TOKENS and m.config == want]
        if deep:
            decode_cell = f"{speed.format_range(deep[0])} (32K)"
    return (speed.format_range(prefill[0]) if prefill else dash, decode_cell)


def decode_rate(row: Row, speed, measurements) -> float:
    """Fastest decode tok/s for a row (top of a range), used only to order tied scores. Unmeasured sorts last."""
    hw_key = next((k for k, v in speed.HARDWARE.items() if v["index_label"] == row.hardware), None)
    mine = [m for m in measurements if m.model_key == row.slug and m.hardware == hw_key and m.metric == speed.METRIC_DECODE]
    headline = [m for m in mine if m.depth_tokens is None]
    deep = [m for m in mine if m.depth_tokens == PREFILL_DEPTH_TOKENS and m.config == DEFAULT_PREFILL_CONFIG.get(row.slug)]
    pick = headline or deep
    return pick[0].tok_s_high if pick else -1.0


def split_name(raw: str) -> tuple[str, str]:
    """Return (display name, build). Build is the trailing parenthetical: quant and engine."""
    name = raw.replace("**", "").strip()
    m = re.search(r"\s*\(([^)]*)\)\s*$", name)
    if not m:
        return name, ""
    return name[: m.start()].strip(), m.group(1).strip()


def detail(hardware: str, build: str, prefill: str, decode: str) -> str:
    """One narrow cell: hardware, build, then prefill (32K) and decode tok/s."""
    parts = [hardware] + ([build] if build else [])
    return ", ".join(parts) + f". Prefill 32K {prefill}, decode {decode} tok/s."


def render_category(label: str, col: int, unit: str, note: str, rows: list[Row], speed, measurements) -> list[str]:
    scored = [r for r in rows if score_value(r.cells[col]) is not None]
    ranked = [r for r in scored if not is_remote(r)]
    ranked.sort(key=lambda r: (score_value(r.cells[col]), decode_rate(r, speed, measurements)), reverse=True)
    remotes = sorted((r for r in scored if is_remote(r)), key=lambda r: score_value(r.cells[col]), reverse=True)

    lines = [f"## {label}", "", note, "",
             "| # | Model | Score | Hardware, build, speed |",
             "|---|---|---|---|"]
    vals = [score_value(r.cells[col]) for r in ranked]

    for idx, r in enumerate(ranked):
        pos = vals.index(vals[idx]) + 1
        shared = vals.count(vals[idx]) > 1
        top = pos <= 3
        rank = f"T-{pos}" if shared else str(pos)
        disp, build = split_name(r.name)
        hl = "**" if top else ""
        pre, dec = speed_cells(r, speed, measurements)
        lines.append(
            f"| {hl}{rank}{hl} | {hl}[{disp}](./../models/{r.slug}.md){hl} | {hl}{score_cell(r, col)}{hl} "
            f"| {detail(r.hardware, build, pre, dec)} |"
        )
    for r in remotes:
        disp, build = split_name(r.name)
        lines.append(f"| \u2014 | {disp} | {score_cell(r, col)} | {detail(r.hardware + ' (REMOTE)', build, '\u2014', '\u2014')} |")
    lines.append("")
    return lines


def build() -> str:
    rows = load_rows()
    speed = load_speed()
    measurements = speed.load_measurements(speed.CSV_PATH)
    lines = [
        "# Smarts",
        "",
        "**Category rankings of every tested model**, derived from [data/index.yaml](../data/index.yaml). "
        "Each table ranks models by their score on that category's benchmark. Ranks are cross-hardware, so a model that "
        "used a bigger card or a faster engine has that advantage baked in. Footnote marks next to a score link to the caveat. Several scores are partial or regraded.",
        "",
        "**Bold marks the top three rows in each table** (any row tied at 3rd place is bold too). "
        "Rows tied on score keep a shared T- rank and are listed fastest decode first. "
        "Remote/datacenter baselines are listed at the bottom under **REMOTE** and never ranked.",
        "",
        "Speed columns come from [speed.csv](../speed/speed.csv). **Decode** is the headline short-context rate. "
        "**Prefill** is measured at 32K tokens of depth, so the two are not at the same context. "
        "A decode figure tagged (32K) was only measured at 32K depth. An em dash means the number is not in speed.csv. "
        "Full speed tables: [speed/](../speed/README.md).",
        "",
    ]
    for cat, header, col, unit, note in CATEGORIES:
        lines += render_category(f"{cat} (top: {header})", col, unit, note, rows, speed, measurements)
    lines.append("Generated by [smarts/build.py](build.py). Edit data/index.yaml, not this file.")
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