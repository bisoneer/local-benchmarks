#!/usr/bin/env python3
"""Build model pages from data/.

Usage:
  python3 -I src/build.py            write models/<slug>.md for every data/models/*.yaml
  python3 -I src/build.py --check    fail if a written page differs from its data

Needs PyYAML and Jinja2. Pilot scope: model pages only.

Column order on multi-machine pages comes from data/hardware.yaml `order`
(RTX 3090 first). Rows only the later machines have sort after shared rows.
"""
import argparse
import re
import statistics
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import jinja2
import yaml

ROOT = Path(__file__).resolve().parent.parent
DASH = "—"
MAX_COLS = 5  # lint: GitHub tables stop scrolling sideways at about this width


def load(path):
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def pct(n, d, dp=1):
    q = Decimal(1).scaleb(-dp)
    return str((Decimal(n) * 100 / Decimal(d)).quantize(q, rounding=ROUND_HALF_UP))


def cell(v):
    """Scalar renders verbatim. {n, d} renders as ratio."""
    if v is None:
        return DASH
    if isinstance(v, dict):
        n, d = v["n"], v["d"]
        if v.get("pct", True):
            return f"{pct(n, d, v.get('dp', 1))}% ({n}/{d})"
        return f"{n}/{d}"
    return str(v)


def md_table(headers, rows, align=None):
    if len(headers) > MAX_COLS:
        raise ValueError(f"table has {len(headers)} columns, limit is {MAX_COLS}: {headers}")
    for r in rows:
        if len(r) != len(headers):
            raise ValueError(f"row width {len(r)} != {len(headers)}: {r}")
    head = "| " + " | ".join(headers) + " |"
    sep = "|" + "|".join("---:" if (align and align[i] == "r") else "---" for i in range(len(headers))) + "|"
    body = ["| " + " | ".join(str(c).replace("|", "\\|") for c in r) + " |" for r in rows]
    return "\n".join([head, sep] + body)


class Fn:
    """GFM footnotes, numbered by the order the page first cites them."""

    def __init__(self, notes):
        self.notes, self.order = notes or {}, []

    def mark(self, fid):
        if fid is None:
            return ""
        if fid not in self.notes:
            raise KeyError(f"footnote '{fid}' not defined")
        if fid not in self.order:
            self.order.append(fid)
        return f"[^{fid}]"

    def rendered(self):
        return [{"id": i, "text": self.notes[i]} for i in self.order]


_STANDING = []


def standing():
    """speed/standing.py, loaded once, for auto-ranked pages (rank.auto: true)."""
    if not _STANDING:
        import importlib.util
        spec = importlib.util.spec_from_file_location("standing", ROOT / "speed" / "standing.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _STANDING.append(mod)
    return _STANDING[0]


def fmt_tps(v):
    return f"{v:.1f}" if isinstance(v, float) else str(v)


def build_model(data, hw_all, glossary, rel_data_path):
    hw_ids = sorted(data["hardware"], key=lambda h: hw_all[h]["order"])
    hw = [hw_all[h] for h in hw_ids]
    first = hw_ids[0]
    fn = Fn(data.get("footnotes"))
    names = [h["name"] for h in hw]
    short = [h["short"] for h in hw]

    def by_hw(row):
        return [cell(row.get(h)) for h in hw_ids]

    def labelled(rows):
        rows = sorted(rows, key=lambda r: first not in r)  # stable: lead machine's rows first
        return [[r["label"] + fn.mark(r.get("fn"))] + by_hw(r) for r in rows]

    def free_table(t):
        return md_table(t["headers"], [[cell(c) for c in r] for r in t["rows"]])

    model_table = md_table(["Field", "Value"], data["model"])

    setup_rows = [] if data.get("remote") else [
        ["GPU"] + [h["gpu"] for h in hw],
        ["CPU"] + [h["cpu"] for h in hw],
        ["RAM"] + [h["ram"] for h in hw],
        ["OS"] + [h["os"] for h in hw],
        ["Power limit"] + [h["power_limit"] for h in hw],
    ] + labelled(data.get("setups", [])) + [
        ["Hardware page"] + [f"[{h['name']}](../{h['page']})" for h in hw],
    ]
    setups_table = md_table([""] + short, setup_rows) if not data.get("remote") else ""
    if data.get("remote"):  # remote API: no local machine, so no machine columns
        setups_table = md_table(["Field", "Value"], [["Served by", data["remote"]]] + [[r["label"], r["value"]] for r in data.get("setups", [])])
    results_table = free_table(data["results_free"]) if data.get("results_free") else (md_table(["Test"] + short, labelled(data["results"])) if data.get("results") else "")
    has_dash = f"| {DASH} |" in results_table or results_table.endswith(f"| {DASH} |")

    rank = None
    if data.get("rank") and data["rank"].get("auto") and standing().structured(data["slug"])["rows"]:
        st = standing().structured(data["slug"])
        rh = hw_all[data["rank"]["hardware"]]
        rank = {"hw_name": rh["name"], "hw_short": rh["short"], "table": md_table(["Test", "Score", "Rank"], st["rows"]),
                "leads": st["leads"], "falls_short": st["falls_short"], "notes": st["notes"]}
    elif data.get("rank") and not data["rank"].get("auto"):
        rk = data["rank"]
        rh = hw_all[rk["hardware"]]
        has_basis = any(r[3] for r in rk["rows"])
        rank = {
            "hw_name": rh["name"],
            "hw_short": rh["short"],
            "table": (md_table(["Test", "Score", "Rank", "Basis"], rk["rows"]) if has_basis
                      else md_table(["Test", "Score", "Rank"], [r[:3] for r in rk["rows"]])),
            "leads": rk["leads"],
            "falls_short": rk["falls_short"],
            "notes": rk.get("notes", []),
        }

    decode_table = runsize_table = None
    if data.get("timing"):
        legs, tm = data["legs"], data["timing"]
        dec_rows, size_rows = [], []
        for leg in legs:
            name = leg["name"]
            label = f"{name} ({leg['items']})" + fn.mark(leg.get("fn"))
            dec_rows.append([label] + [fmt_tps(tm[h][name]["tps"]) for h in hw_ids])
            size_rows.append([label] + [f"{tm[h][name]['time']}, {tm[h][name]['tokens']:,}" for h in hw_ids])
        med, rng = [], []
        for h in hw_ids:
            vals = [tm[h][l["name"]]["tps"] for l in legs if l.get("headline")]
            m, lo, hi = statistics.median(vals), min(vals), max(vals)
            s = data["timing_stated"][h]
            if round(m) != s["median"] or lo != s["low"] or hi != s["high"]:
                raise ValueError(f"{h}: computed median/range {m}, {lo}, {hi} != stated {s}")
            med.append(str(s["median"]))
            rng.append(f"{lo} to {hi}")
        dec_rows.append(["**Median, six headline legs**"] + med)
        dec_rows.append(["Range, six headline legs"] + rng)
        decode_table = md_table(["Leg (items)"] + [x + " tok/s" for x in short], dec_rows)
        runsize_table = md_table(["Leg (items)"] + [x + " (time, tokens)" for x in short], size_rows)

    speed_tables = [{"title": t.get("title"), "table": free_table(t)} for t in data.get("speed_tables", [])]
    details = [{"title": d["title"], "table": md_table(["Item"] + short, labelled(d["rows"]))}
               for d in data.get("details", [])]
    def blocks(items):
        out = []
        for b in items or []:
            if isinstance(b, str):
                out.append(b.rstrip("\n"))
            elif "h" in b:
                out.append("### " + b["h"])
            else:
                out.append(free_table(b))
        return out

    sections = []
    for s in data.get("sections", []):
        legacy = list(s.get("lines", []))
        for t in s.get("tables", []):
            legacy += ([f"### {t['title']}"] if t.get("title") else []) + [free_table(t)]
        sections.append({"title": s["title"], "blocks": [x.rstrip("\n") for x in legacy] + blocks(s.get("blocks"))})

    glossary_table = md_table(["Term", "Meaning"], [[glossary[t]["term"], glossary[t]["meaning"] + (" " + glossary[t]["multi"] if len(hw) > 1 and glossary[t].get("multi") else "")] for t in data["terms"]])
    sources_table = md_table(["Item", "Link"], data["sources"])

    where = f"{len(hw)} machines: " + " and ".join(names) if len(hw) > 1 else names[0]
    assert len(data["lead"].split()) <= 70, f"lead over 70 words ({len(data['lead'].split())}): {data_path}"
    sep = "\n\n" if "\n" in data["lead"] else " "
    intro = f"{data['lead']}{sep}Tested on {where}."
    ctx = dict(
        data_path=rel_data_path, title=data["title"], intro=intro, model_table=model_table,
        setups_table=setups_table, setups_note=data.get("setups_note"), results_table=results_table, rank=rank,
        decode_table=decode_table, runsize_table=runsize_table, speed_tables=speed_tables, details=details,
        sections=sections, results_blocks=blocks(data.get("results_notes")), speed_blocks=blocks(data.get("speed_blocks")), speed_title=data.get("speed_title"), serving=data.get("serving"), glossary_table=glossary_table,
        sources_table=sources_table, footnotes=None, has_dash=has_dash,
    )
    return ctx, fn


def render(ctx, fn, env):
    ctx["footnotes"] = []
    body = env.get_template("model.md.j2").render(**ctx)
    for fid in re.findall(r"\[\^([\w-]+)\]", body):
        fn.mark(fid)  # inline [^id] cites, in page order, after any marked by row keys
    ctx["footnotes"] = fn.rendered()
    out = env.get_template("model.md.j2").render(**ctx)
    out = re.sub(r"\n{3,}", "\n\n", out).rstrip() + "\n"
    return out


def lint(text, path):
    problems = []
    for i, line in enumerate(text.splitlines(), 1):
        if "—" in line and not line.startswith("|") and "means the source" not in line and not line.startswith("<!--"):
            problems.append(f"{path}:{i}: em dash outside table")
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    hw_all = load(ROOT / "data/hardware.yaml")
    glossary = load(ROOT / "data/glossary.yaml")
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader(ROOT / "src/templates"),
        trim_blocks=True, lstrip_blocks=True, keep_trailing_newline=True, undefined=jinja2.StrictUndefined,
    )
    bad = 0
    for dp in sorted((ROOT / "data/models").glob("*.yaml")):
        data = load(dp)
        ctx, fn = build_model(data, hw_all, glossary, dp.relative_to(ROOT).as_posix())
        text = render(ctx, fn, env)
        out = ROOT / "models" / f"{data['slug']}.md"
        problems = lint(text, out.relative_to(ROOT))
        for p in problems:
            print("LINT", p)
        bad += len(problems)
        if args.check:
            if not out.exists() or out.read_text(encoding="utf-8") != text:
                print(f"DRIFT {out.relative_to(ROOT)}")
                bad += 1
        else:
            out.write_text(text, encoding="utf-8")
            print(f"wrote {out.relative_to(ROOT)} ({len(text.splitlines())} lines)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
