"""Render speed/README.md from speed/speed.csv and the models/README.md index."""

from __future__ import annotations

import argparse
import csv
import re
import statistics
import sys
from dataclasses import dataclass
from pathlib import Path

SPEED_DIR = Path(__file__).resolve().parent
REPO_ROOT = SPEED_DIR.parent
CSV_PATH = SPEED_DIR / "speed.csv"
BENCH_CSV_PATH = SPEED_DIR / "benchmarks.csv"
OUTPUT_PATH = SPEED_DIR / "README.md"
MODELS_INDEX_PATH = REPO_ROOT / "models" / "README.md"

LAST_UPDATED = "2026-12-02"
COMPARISON_DEPTH_TOKENS = 32768
COMPARISON_DEPTH_LABEL = "32K"
MODELS_INDEX_HARDWARE_COLUMN = 2
MODELS_INDEX_FIRST_DATA_ROW_MARKER = "| Model |"

REQUIRED_COLUMNS = (
    "model_key", "model", "config", "hardware", "metric", "depth_tokens",
    "tok_s_low", "tok_s_high", "engine", "quant", "speculation", "context",
    "source", "note",
)
METRIC_DECODE = "decode"
METRIC_PREFILL = "prefill"
VALID_METRICS = (METRIC_DECODE, METRIC_PREFILL)

HARDWARE = {
    "rtx-3090": {
        "title": "RTX 3090 24 GB",
        "readme": "../hardware/rtx-3090/README.md",
        "index_label": "RTX 3090 24 GB",
    },
    "rtx-3080-20gb-dual-mod": {
        "title": "2x RTX 3080 20 GB (modded)",
        "readme": "../hardware/rtx-3080-20gb-dual-mod/README.md",
        "index_label": "2× RTX 3080 20 GB (modded)",
    },
}

# Models that have a speed number somewhere in the repo but must not be ranked.
EXCLUDED = {
    "hyperqwen": "Rejected. The model page says its results were mislabeled files from other models, so its 162 tok/s is not trusted.",
    "nous-deepseek-v4-flash": "Remote API baseline. It never ran on this hardware.",
}

# Hardware-first sections where depth tables do not apply yet.


@dataclass(frozen=True)
class Measurement:
    """One measured number from speed.csv."""

    model_key: str
    model: str
    config: str
    hardware: str
    metric: str
    depth_tokens: int | None
    tok_s_low: float
    tok_s_high: float
    engine: str
    quant: str
    speculation: str
    context: str
    source: str
    note: str

    @property
    def midpoint(self) -> float:
        """Rank key: the middle of the quoted range."""
        return (self.tok_s_low + self.tok_s_high) / 2

    @property
    def label(self) -> str:
        """Model name with its config, when one is set."""
        return f"{self.model} ({self.config})" if self.config else self.model


@dataclass(frozen=True)
class IndexedModel:
    """One row of the models/README.md index."""

    key: str
    name: str
    hardware_label: str


def format_number(value: float) -> str:
    """Render a tok/s figure without trailing zeros."""
    if value >= 100:
        return f"{value:,.0f}"
    return f"{value:g}"


def format_range(measurement: Measurement) -> str:
    """Render a tok/s figure, or a low-high range when the page gave one."""
    low = format_number(measurement.tok_s_low)
    if measurement.tok_s_low == measurement.tok_s_high:
        return low
    return f"{low}-{format_number(measurement.tok_s_high)}"


def format_context(context: str) -> str:
    """Add thousands separators to numeric context sizes."""
    return f"{int(context):,}" if context.isdigit() else context


def model_link(label: str, source: str) -> str:
    """Link a model label to its repo-relative source page from inside speed/."""
    return f"[{label}](../{source})"


def parse_measurement(row: dict[str, str], line_number: int) -> Measurement:
    """Validate one CSV row and convert it to a Measurement."""
    missing = [column for column in REQUIRED_COLUMNS if column not in row]
    if missing:
        raise ValueError(f"speed.csv missing columns: {missing}")
    if row["metric"] not in VALID_METRICS:
        raise ValueError(f"line {line_number}: unknown metric {row['metric']!r}")
    if row["hardware"] not in HARDWARE:
        raise ValueError(f"line {line_number}: unknown hardware {row['hardware']!r}")
    source_path = REPO_ROOT / row["source"]
    if not source_path.is_file():
        raise ValueError(f"line {line_number}: source file not found: {row['source']}")
    low = float(row["tok_s_low"])
    high = float(row["tok_s_high"])
    if low <= 0 or high < low:
        raise ValueError(f"line {line_number}: bad tok/s range {low}-{high}")
    depth = int(row["depth_tokens"]) if row["depth_tokens"] else None
    return Measurement(
        model_key=row["model_key"],
        model=row["model"],
        config=row["config"],
        hardware=row["hardware"],
        metric=row["metric"],
        depth_tokens=depth,
        tok_s_low=low,
        tok_s_high=high,
        engine=row["engine"],
        quant=row["quant"],
        speculation=row["speculation"],
        context=row["context"],
        source=row["source"],
        note=row["note"],
    )


def load_measurements(path: Path) -> list[Measurement]:
    """Read and validate every row in speed.csv."""
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        # Line 1 is the header, so data starts at line 2.
        return [parse_measurement(row, line_number) for line_number, row in enumerate(reader, start=2)]


def load_indexed_models(path: Path) -> list[IndexedModel]:
    """Parse models/README.md for the model key and hardware of every row."""
    link_pattern = re.compile(r"\[(?P<name>[^\]]+)\]\(\./(?P<stem>[^)]+)\.md\)")
    models: list[IndexedModel] = []
    in_table = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith(MODELS_INDEX_FIRST_DATA_ROW_MARKER):
            in_table = True
            continue
        if not in_table or not line.startswith("|") or line.startswith("|---"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        link = link_pattern.search(cells[0])
        if link:
            key, name = link.group("stem"), link.group("name")
        else:
            key = name = cells[0]
        name = name.replace("**", "")
        models.append(IndexedModel(key=key, name=name, hardware_label=cells[MODELS_INDEX_HARDWARE_COLUMN]))
    return models


@dataclass(frozen=True)
class SpeedTest:
    """One speed test: a metric at a depth (None means short context)."""

    slug: str
    title: str
    metric: str
    depth_tokens: int | None
    blurb: str


SPEED_TESTS = (
    SpeedTest("decode", "Decode, short context", METRIC_DECODE, None,
              "Headline decode figure from each model page, taken during that model's battery run."),
    SpeedTest("decode-32k", f"Decode at {COMPARISON_DEPTH_LABEL} context", METRIC_DECODE, COMPARISON_DEPTH_TOKENS,
              f"Decode speed after a {COMPARISON_DEPTH_LABEL}-token prompt. The like-for-like decode view."),
    SpeedTest("prefill-32k", f"Prefill at {COMPARISON_DEPTH_LABEL} context", METRIC_PREFILL, COMPARISON_DEPTH_TOKENS,
              f"Prompt processing speed on a {COMPARISON_DEPTH_LABEL}-token prompt."),
)


def test_rows(measurements: list[Measurement], hardware: str, test: SpeedTest) -> list[Measurement]:
    """Measurements for one test on one hardware, fastest first."""
    return sorted(
        (m for m in measurements
         if m.hardware == hardware and m.metric == test.metric and m.depth_tokens == test.depth_tokens),
        key=lambda m: m.midpoint,
        reverse=True,
    )


def rank_rows(rows: list[Measurement]) -> list[tuple[str, bool]]:
    """Competition ranks for rows sorted fastest first: (display rank, is top 3). Ties share a T- rank."""
    ranks: list[tuple[str, bool]] = []
    for row in rows:
        rank = 1 + sum(1 for other in rows if other.midpoint > row.midpoint)
        tied = sum(1 for other in rows if other.midpoint == row.midpoint) > 1
        ranks.append((f"T-{rank}" if tied else str(rank), rank <= 3))
    return ranks


def render_overview(measurements: list[Measurement], hardware: str) -> list[str]:
    """Render one summary row per test: how many readings, average, median, fastest."""
    lines = [
        "| Test | Rows | Average tok/s | Median tok/s | Fastest |",
        "|---|---|---|---|---|",
    ]
    for test in SPEED_TESTS:
        rows = test_rows(measurements, hardware, test)
        if not rows:
            continue
        values = [m.midpoint for m in rows]
        fastest = rows[0]
        lines.append(
            f"| [{test.title}](#{anchor_for(hardware, test)}) | {len(rows)} | {format_number(round(statistics.mean(values), 1))} "
            f"| {format_number(round(statistics.median(values), 1))} | {model_link(fastest.label, fastest.source)} ({format_range(fastest)}) |"
        )
    return lines


def anchor_for(hardware: str, test: SpeedTest) -> str:
    """GitHub-style anchor for a per-hardware test heading."""
    text = f"{HARDWARE[hardware]['title']} {test.title}".lower()
    text = re.sub(r"[^a-z0-9 -]", "", text)
    return text.replace(" ", "-")


def render_test_table(measurements: list[Measurement], hardware: str, test: SpeedTest) -> list[str]:
    """Render one ranked per-test table with the top 3 in bold."""
    rows = test_rows(measurements, hardware, test)
    if not rows:
        return ["No figures for this test on this hardware yet."]
    lines = [
        f"| Rank | Model | {test.metric.capitalize()} tok/s | Engine | Quant | Speculation | Context |",
        "|---|---|---|---|---|---|---|",
    ]
    for m, (rank, top) in zip(rows, rank_rows(rows)):
        hl = "**" if top else ""
        lines.append(
            f"| {hl}{rank}{hl} | {hl}{model_link(m.label, m.source)}{hl} | **{format_range(m)}** | {m.engine} "
            f"| {m.quant} | {m.speculation} | {format_context(m.context)} |"
        )
    notes = [f"- **{m.label}:** {m.note}." for m in rows if m.note]
    return lines + ([""] + notes if notes else [])


def render_other_prefill(measurements: list[Measurement], hardware: str) -> list[str]:
    """Render prefill figures taken at a depth other than the comparison depth."""
    rows = [
        m for m in measurements
        if m.hardware == hardware and m.metric == METRIC_PREFILL
        and m.depth_tokens is not None and m.depth_tokens != COMPARISON_DEPTH_TOKENS
    ]
    if not rows:
        return []
    lines = ["### Prefill measured at other depths (not ranked)", ""]
    for m in rows:
        lines.append(
            f"- **{model_link(m.model, m.source)}:** {format_range(m)} tok/s on a {m.depth_tokens:,}-token prompt. {m.note}."
        )
    return lines + [""]


def render_not_measured(
    measurements: list[Measurement], indexed: list[IndexedModel], hardware: str
) -> list[str]:
    """List indexed models on this hardware that have no speed number at all."""
    label = HARDWARE[hardware]["index_label"]
    measured = {m.model_key for m in measurements if m.hardware == hardware}
    missing = [
        model for model in indexed
        if model.hardware_label == label and model.key not in measured and model.key not in EXCLUDED
    ]
    if not missing:
        return ["Every model indexed on this hardware has at least one speed figure."]
    names = ", ".join(model.name for model in sorted(missing, key=lambda model: model.name.lower()))
    return [f"{len(missing)} models have no speed figure on this hardware: {names}."]


BENCH_COLUMNS = ("model_key", "model", "config", "hardware", "test", "tok_s", "source", "note")
BENCH_ORDER = (
    "MATH-500", "HumanEval+", "GPQA-Diamond", "MMLU", "IFEval", "IFBench",
    "LiveCodeBench", "HermesAgent-20", "Refusal", "Reasoning bench", "Tool-eval bench",
)
BENCH_MIN_ROWS = 2


@dataclass(frozen=True)
class BenchReading:
    """Whole-run throughput for one benchmark leg: completion tokens over wall clock."""

    model: str
    config: str
    hardware: str
    test: str
    tok_s: float
    source: str
    note: str

    @property
    def midpoint(self) -> float:
        """Rank key. Shares its name with Measurement so rank_rows works on both."""
        return self.tok_s

    @property
    def label(self) -> str:
        """Model name with its config, when one is set."""
        return f"{self.model} ({self.config})" if self.config else self.model


def _quoted_in(source: str, value: str) -> bool:
    """True when the source page quotes this throughput, at full or rounded precision."""
    text = (REPO_ROOT / source).read_text(encoding="utf-8")
    number = float(value)
    forms = {value, f"{number:.1f}", f"{number:.0f}"}
    return any(re.search(rf"(?<![\d.]){re.escape(form)}(?![\d])", text) for form in forms)


def load_bench_readings(path: Path) -> list[BenchReading]:
    """Read and validate every row in benchmarks.csv."""
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = [column for column in BENCH_COLUMNS if column not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"benchmarks.csv missing columns: {missing}")
        readings: list[BenchReading] = []
        for line_number, row in enumerate(reader, start=2):
            if row["hardware"] not in HARDWARE:
                raise ValueError(f"benchmarks.csv line {line_number}: unknown hardware {row['hardware']!r}")
            if row["test"] not in BENCH_ORDER:
                raise ValueError(f"benchmarks.csv line {line_number}: unknown test {row['test']!r}")
            if not (REPO_ROOT / row["source"]).is_file():
                raise ValueError(f"benchmarks.csv line {line_number}: source file not found: {row['source']}")
            tok_s = float(row["tok_s"])
            if tok_s <= 0:
                raise ValueError(f"benchmarks.csv line {line_number}: bad tok/s {tok_s}")
            if not _quoted_in(row["source"], row["tok_s"]):
                raise ValueError(f"benchmarks.csv line {line_number}: {row['tok_s']} tok/s not found in {row['source']}")
            readings.append(BenchReading(row["model"], row["config"], row["hardware"], row["test"], tok_s, row["source"], row["note"]))
    return readings


def render_bench_tables(readings: list[BenchReading], hardware: str) -> list[str]:
    """Render one ranked throughput table per benchmark, top 3 bold. Single-reading tests get a one-line mention."""
    info = HARDWARE[hardware]
    mine = [r for r in readings if r.hardware == hardware]
    if not mine:
        return []
    lines = [f"### {info['title']} throughput by benchmark", "",
             "Whole-run throughput: completion tokens over wall clock. It runs a little under raw decode "
             "because it includes prompt time, tool calls and grading waits.", "",
             "**The data is thin.** Most tables have two or three rows because only a few models logged a "
             "throughput per leg. A model missing here was not timed, it is not slow. Backfill is pending.", ""]
    singles: list[str] = []
    for test in BENCH_ORDER:
        rows = sorted((r for r in mine if r.test == test), key=lambda r: r.tok_s, reverse=True)
        if len(rows) < BENCH_MIN_ROWS:
            singles += [f"{r.test} ({r.label}, {format_number(r.tok_s)} tok/s)" for r in rows]
            continue
        lines += [f"#### {test}", "", "| Rank | Model | Throughput tok/s | Run |", "|---|---|---|---|"]
        for r, (rank, top) in zip(rows, rank_rows(rows)):
            hl = "**" if top else ""
            lines.append(f"| {hl}{rank}{hl} | {hl}{model_link(r.label, r.source)}{hl} | **{format_number(r.tok_s)}** | {r.note} |")
        lines.append("")
    if singles:
        lines += ["Only one reading each, so not ranked: " + "; ".join(singles) + ".", ""]
    return lines


def render_hardware_section(
    measurements: list[Measurement], indexed: list[IndexedModel], readings: list[BenchReading], hardware: str
) -> list[str]:
    """Render one hardware's full section: overview, then one table per test."""
    info = HARDWARE[hardware]
    lines = [f"## {info['title']}", "", f"Setup and power notes: [{info['title']} README]({info['readme']}#system).", ""]
    lines += ["### Overview", ""]
    lines += render_overview(measurements, hardware) + [""]
    for test in SPEED_TESTS:
        lines += [f"### {info['title']} {test.title}", "", test.blurb, ""]
        lines += render_test_table(measurements, hardware, test) + [""]
    lines += render_other_prefill(measurements, hardware)
    lines += render_bench_tables(readings, hardware)
    lines += ["### Not measured", ""]
    lines += render_not_measured(measurements, indexed, hardware) + [""]
    return lines


def render_excluded() -> list[str]:
    """Render the excluded-models section."""
    lines = ["## Left out on purpose", ""]
    lines += [f"- **{key}:** {reason}" for key, reason in EXCLUDED.items()]
    return lines + [""]


def render_page(measurements: list[Measurement], indexed: list[IndexedModel], readings: list[BenchReading]) -> str:
    """Render the whole speed page."""
    lines = [
        "<!-- Generated by speed/build.py from speed/speed.csv. Edit the CSV, not this file. -->",
        "# Speed",
        "",
        f"**Last updated:** {LAST_UPDATED}",
        "",
        "## TL;DR",
        "",
        "Each hardware has an overview (average and median per test) and one ranked table per test: short-context decode, "
        f"decode at {COMPARISON_DEPTH_LABEL}, and prefill at {COMPARISON_DEPTH_LABEL}. Short-context decode covers the most models. "
        f"Only a handful of configs were measured at {COMPARISON_DEPTH_LABEL}, so those two tables are short. "
        "After them, one table per benchmark ranks whole-run throughput from the battery legs (MATH-500, HumanEval+, MMLU and the rest).",
        "",
        "## How to read the rankings",
        "",
        "- **Bold** marks the top three ranks of each per-test table (ties are included).",
        "- **Overview** averages and medians use each row's midpoint, and the Rows column says how many rows went in (one per model config). A median of two readings is not much of a median.",
        "- **Short-context decode** is the figure on each model page. Configs differ: speculative decode on or off, quant, context size, engine. "
        "Read the columns beside the rank before comparing two rows. A speculating model and a plain one are not on equal footing.",
        "- **Ranges** (for example 140-186) are what the page reported. Rank uses the middle of the range. Equal figures share a T- rank.",
        f"- **{COMPARISON_DEPTH_LABEL} tables** are the like-for-like view. Two tests supply them, with different decode lengths "
        "(200 tokens for the spec-decode test, 1,024 for ctxspeed), so decode there is close but not identical.",
        "- **Benchmark tables** rank throughput over a whole battery leg, not raw decode. Legs differ in thinking mode, token budget and item count, and only the models that logged a throughput are listed. A model missing from a table was not timed, it is not slow. A benchmark with one reading is mentioned, not ranked.",
        "- **Blank means unmeasured.** A model with no prefill figure is not slow at prefill. It was never timed.",
        "- **Power cap:** every RTX 3090 figure was taken at a 300 W limit, about 15-20% under what the card does at its 350 W default.",
        "",
    ]
    for hardware in HARDWARE:
        lines += render_hardware_section(measurements, indexed, readings, hardware)
    lines += render_excluded()
    lines += [
        "## Where the data comes from",
        "",
        "[speed.csv](speed.csv) holds one measured fact per row, each with the page it was read from. "
        "[benchmarks.csv](benchmarks.csv) does the same for per-benchmark throughput. "
        "[build.py](build.py) turns it into this page: `python3 -I speed/build.py` writes it and `python3 -I speed/build.py --check` fails if the page is stale. "
        "Full depth curves live in the [context-depth speed test](../hardware/rtx-3090/test/test_context-depth-speed.md) "
        "and the [MTP vs DFlash2 test](../hardware/rtx-3090/test/test_spec-decode-mtp-vs-dflash.md).",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    """Write the page, or with --check verify the committed page is current."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="exit 1 if speed/README.md is out of date")
    args = parser.parse_args()
    page = render_page(load_measurements(CSV_PATH), load_indexed_models(MODELS_INDEX_PATH), load_bench_readings(BENCH_CSV_PATH))
    if args.check:
        current = OUTPUT_PATH.read_text(encoding="utf-8") if OUTPUT_PATH.exists() else ""
        if current != page:
            print("speed/README.md is out of date. Run: python3 -I speed/build.py", file=sys.stderr)
            return 1
        print("speed/README.md is current.")
        return 0
    OUTPUT_PATH.write_text(page, encoding="utf-8")
    print(f"Wrote {OUTPUT_PATH.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
