"""Render speed/README.md from speed/speed.csv and the models/README.md index."""

from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import dataclass
from pathlib import Path

SPEED_DIR = Path(__file__).resolve().parent
REPO_ROOT = SPEED_DIR.parent
CSV_PATH = SPEED_DIR / "speed.csv"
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
NO_DEPTH_DATA_TEXT = "No prefill or depth measurements exist for this hardware yet."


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


def source_link(source: str) -> str:
    """Link a repo-relative source path from inside speed/."""
    return f"[{Path(source).name}](../{source})"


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


def render_headline_decode(measurements: list[Measurement], hardware: str) -> list[str]:
    """Render the ranked headline decode table for one hardware."""
    rows = sorted(
        (m for m in measurements if m.hardware == hardware and m.metric == METRIC_DECODE and m.depth_tokens is None),
        key=lambda m: m.midpoint,
        reverse=True,
    )
    if not rows:
        return ["No headline decode figures for this hardware."]
    lines = [
        "| Rank | Model | Decode tok/s | Engine | Quant | Speculation | Context | Source |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for rank, m in enumerate(rows, start=1):
        # bold top 3 by rank, including any row tied at 3rd
        tie = rank > 3 and format_range(m) == format_range(rows[2])
        hl = "**" if rank <= 3 or tie else ""
        lines.append(
            f"| {hl}{rank}{hl} | {hl}{m.label}{hl} | **{format_range(m)}** | {m.engine} | {m.quant} | {m.speculation} "
            f"| {format_context(m.context)} | {source_link(m.source)} |"
        )
    notes = [f"- **{m.model}:** {m.note}." for m in rows if m.note]
    return lines + [""] + notes


def render_depth_table(measurements: list[Measurement], hardware: str) -> list[str]:
    """Render prefill and decode at the shared comparison depth, ranked by prefill."""
    at_depth = [
        m for m in measurements
        if m.hardware == hardware and m.depth_tokens == COMPARISON_DEPTH_TOKENS
    ]
    prefill = {(m.model_key, m.config): m for m in at_depth if m.metric == METRIC_PREFILL}
    decode = {(m.model_key, m.config): m for m in at_depth if m.metric == METRIC_DECODE}
    keys = sorted(prefill.keys() & decode.keys(), key=lambda k: prefill[k].midpoint, reverse=True)
    if not keys:
        return [NO_DEPTH_DATA_TEXT]
    decode_rank = {
        key: position
        for position, key in enumerate(sorted(keys, key=lambda k: decode[k].midpoint, reverse=True), start=1)
    }
    lines = [
        "| Prefill rank | Model | Prefill tok/s | Decode tok/s | Decode rank | Speculation | Source |",
        "|---|---|---|---|---|---|---|",
    ]
    for position, key in enumerate(keys, start=1):
        pre, dec = prefill[key], decode[key]
        # bold top 3 on either the prefill or the decode rank (ties at 3rd included)
        pre_top = position <= 3 or (position > 3 and pre.midpoint == prefill[keys[2]].midpoint)
        dec_top = decode_rank[key] <= 3 or (decode_rank[key] > 3 and dec.midpoint == sorted(
            decode[k].midpoint for k in keys
        )[-3])
        hl = "**" if pre_top or dec_top else ""
        lines.append(
            f"| {hl}{position}{hl} | {hl}{pre.label}{hl} | **{format_range(pre)}** | {format_range(dec)} "
            f"| {hl}{decode_rank[key]}{hl} | {pre.speculation} | {source_link(pre.source)} |"
        )
    return lines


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
            f"- **{m.model}:** {format_range(m)} tok/s on a {m.depth_tokens:,}-token prompt "
            f"({source_link(m.source)}). {m.note}."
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


def render_hardware_section(
    measurements: list[Measurement], indexed: list[IndexedModel], hardware: str
) -> list[str]:
    """Render one hardware's full section."""
    info = HARDWARE[hardware]
    lines = [f"## {info['title']}", "", f"Setup and power notes: [{info['title']} README]({info['readme']}#system).", ""]
    lines += ["### Decode, ranked by the headline figure on each model page", ""]
    lines += render_headline_decode(measurements, hardware) + [""]
    lines += [f"### Prefill and decode at {COMPARISON_DEPTH_LABEL} context, ranked by prefill", ""]
    lines += render_depth_table(measurements, hardware) + [""]
    lines += render_other_prefill(measurements, hardware)
    lines += ["### Not measured", ""]
    lines += render_not_measured(measurements, indexed, hardware) + [""]
    return lines


def render_excluded() -> list[str]:
    """Render the excluded-models section."""
    lines = ["## Left out on purpose", ""]
    lines += [f"- **{key}:** {reason}" for key, reason in EXCLUDED.items()]
    return lines + [""]


def render_page(measurements: list[Measurement], indexed: list[IndexedModel]) -> str:
    """Render the whole speed page."""
    comparison_rows = len({
        (m.model_key, m.config) for m in measurements
        if m.depth_tokens == COMPARISON_DEPTH_TOKENS and m.metric == METRIC_PREFILL
    })
    lines = [
        "<!-- Generated by speed/build.py from speed/speed.csv. Edit the CSV, not this file. -->",
        "# Speed",
        "",
        f"**Last updated:** {LAST_UPDATED}",
        "",
        "## TL;DR",
        "",
        "Decode ranks every model that has a speed figure. Prefill ranks only the models that were timed on a long prompt, and that is a short list. "
        f"Only {comparison_rows} configs were measured at the same depth ({COMPARISON_DEPTH_LABEL}), so that is the one table where prefill and decode compare fairly. "
        "Everything else is a headline number taken from a model page, under whatever config that model ran.",
        "",
        "## How to read the rankings",
        "",
        "- **Bold** marks the top three rows of each ranked table (ties at 3rd are included).",
        "- **Headline decode** is the figure on each model page, measured during that model's battery run. Configs differ: speculative decode on or off, quant, context size, engine. "
        "Read the columns beside the rank before comparing two rows. A speculating model and a plain one are not on equal footing.",
        "- **Ranges** (for example 140-186) are what the page reported. Rank uses the middle of the range.",
        f"- **{COMPARISON_DEPTH_LABEL} table** is the only like-for-like view. Two tests supply it, with different decode lengths "
        "(200 tokens for the spec-decode test, 1,024 for ctxspeed), so decode there is close but not identical.",
        "- **Blank means unmeasured.** A model with no prefill figure is not slow at prefill. It was never timed.",
        "- **Power cap:** every RTX 3090 figure was taken at a 300 W limit, about 15-20% under what the card does at its 350 W default.",
        "",
    ]
    for hardware in HARDWARE:
        lines += render_hardware_section(measurements, indexed, hardware)
    lines += render_excluded()
    lines += [
        "## Where the data comes from",
        "",
        "[speed.csv](speed.csv) holds one measured fact per row, each with the page it was read from. "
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
    page = render_page(load_measurements(CSV_PATH), load_indexed_models(MODELS_INDEX_PATH))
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
