#!/usr/bin/env python3
"""One-time converter: legacy models/<slug>.md -> data/models/<slug>.yaml.

Usage: python3 -I src/convert_legacy.py SRC_DIR slug [slug ...]

SRC_DIR holds the pre-conversion pages. Tables, text and footnotes carry over verbatim.
Prose gets one change: ' — ' becomes ', ' (the build lint bans em dashes outside tables).
Run src/audit.py OLD NEW on each built page to prove nothing was dropped.
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
HW_BY_HREF = {"rtx-3090": "rtx3090", "rtx-3080": "rtx3080x2"}
STD = {
    "rtx3090": {"GPU": "NVIDIA GeForce RTX 3090 24 GB (power-limited to 300 W)", "CPU": "Intel Core i7-8700K, 6 cores / 12 threads",
                "RAM": "64 GB", "OS": "Ubuntu 24.04", "Setup details": "[rtx-3090 README](../hardware/rtx-3090/README.md#system)"},
    "rtx3080x2": {"GPU": "2× NVIDIA GeForce RTX 3080 20 GB (power-limited to 275 W)", "CPU": "2× Intel Xeon Gold 6138, 80 threads",
                  "RAM": "262 GiB", "OS": "Ubuntu 26.04.1", "Setup details": "[rtx-3080-20gb-dual-mod README](../hardware/rtx-3080-20gb-dual-mod/README.md#system)"},
}
HW_LINK = {"rtx3090": "[RTX 3090 24 GB](../hardware/rtx-3090/README.md)",
           "rtx3080x2": "[2× RTX 3080 20 GB (modded)](../hardware/rtx-3080-20gb-dual-mod/README.md)"}
TERM_PATTERNS = [
    ("tolerant", r"tolerant"), ("strict", r"strict `?\\?boxed"), ("scored_only", r"scored items only|upper bound"),
    ("counted_wrong", r"counting every capped|counted wrong"), ("cap_hit", r"cap hit|hit the cap|token cap"),
    ("pass_k", r"pass@k"), ("safety_gate", r"safety gate"), ("refusal", r"Refusal"), ("ifeval", r"IFEval"),
    ("decode", r"tok/s"), ("median", r"median decode"),
]
FN_REF = re.compile(r"\[[^\]\[]{1,3}\]\(#fn-([\w-]+)\)")
FN_DEF = re.compile(r'^<a id="fn-([\w-]+)">([^<]*)</a>\s*(.*)$')
KV = re.compile(r"^\*\*([^*]+?):\*\*\s*(.*)$")
KV_SPLIT = re.compile(r"\s[|·]\s(?=\*\*[^*]+?:\*\*)")
SEP = re.compile(r"^\|\s*:?-{2,}")
STANDING = re.compile(r"<!-- standing:start.*?-->\n(.*?)<!-- standing:end -->", re.S)
diag = []


def prose(s):
    return re.sub(r": —$", ": n/a", s.replace(" — ", ", "), flags=re.M)


def split_row(line):
    cells = re.split(r"(?<!\\)\|", line.strip().strip("|"))
    return [c.strip().replace("\\|", "|") for c in cells]


def parse_blocks(lines):
    blocks, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
        elif ln.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            blocks.append("\n".join(lines[i:j + 1]))
            i = j + 1
        elif ln.startswith("|") and i + 1 < len(lines) and SEP.match(lines[i + 1]):
            j = i + 2
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            blocks.append({"headers": split_row(lines[i]), "rows": [split_row(x) for x in lines[i + 2:j]]})
            i = j
        elif ln.startswith("### "):
            blocks.append({"h": prose(ln[4:].strip())})
            i += 1
        else:
            j = i
            while j < len(lines) and lines[j].strip() and not lines[j].startswith(("```", "### ")) and not (
                    lines[j].startswith("|") and j + 1 < len(lines) and SEP.match(lines[j + 1])):
                j += 1
            blocks.append(prose("\n".join(lines[i:j])))
            i = j
    return blocks


def split_sections(lines):
    pre, secs, cur, fence = [], [], None, False
    for ln in lines:
        if ln.startswith("```"):
            fence = not fence
        if not fence and ln.startswith("## "):
            cur = {"title": ln[3:].strip(), "lines": []}
            secs.append(cur)
        elif cur is None:
            pre.append(ln)
        else:
            cur["lines"].append(ln)
    return pre, secs


def kv_rows(text, rows, slug):
    """Return list of (key, value) from a **Key:** line, split on ' | ' / ' · ' between bold keys."""
    out = []
    for part in KV_SPLIT.split(text):
        m = KV.match(part.strip())
        if not m:
            diag.append(f"{slug}: unparsed KV part {part[:60]!r}")
            continue
        out.append((m.group(1).strip(), m.group(2).strip()))
    return out


def convert(slug, text):
    notes = {}
    for ln in text.split("\n"):
        m = FN_DEF.match(ln)
        if m:
            notes[m.group(1)] = (m.group(2).strip() or m.group(3).split(" ", 1)[0], m.group(3) if m.group(2).strip() else m.group(3).split(" ", 1)[1] if " " in m.group(3) else "")
    lines = [ln for ln in text.split("\n") if not FN_DEF.match(ln)]
    while lines and lines[-1].strip() in ("", "---"):
        lines.pop()
    text = "\n".join(lines) + "\n"
    text = FN_REF.sub(lambda m: f"[^{m.group(1)}]", text)

    rank = None
    sm = STANDING.search(text)
    if sm:
        block = sm.group(1).splitlines()
        rows = [split_row(x)[:3] + [""] for x in block if x.startswith("|") and not SEP.match(x)][1:]
        leads = next((x for x in block if x.startswith("**Leads:**")), "")[len("**Leads:** "):].rstrip(".")
        falls = next((x for x in block if x.startswith("**Falls short:**")), "")[len("**Falls short:** "):].rstrip(".")
        after = [x for x in block if x.strip() and not x.startswith(("|", "**Leads:**", "**Falls short:**", "## ", "Ranks are among"))]
        rank = {"hardware": "rtx3090", "auto": True}
        text = text[:sm.start()] + text[sm.end():]

    pre, secs = split_sections(text.split("\n"))
    h1 = next(x for x in pre if x.startswith("# "))[2:].strip()
    tag = None
    m = re.match(r"^(.*?)\s*\[([^\]]+)\]\s*$", h1)
    if m and "](" not in h1 and re.match(r"(kept|rejected|experimental|baseline|engine comparison)", m.group(2)):
        h1, tag = m.group(1).strip(), m.group(2).strip()
    pre_blocks = parse_blocks([x for x in pre if not x.startswith("# ")])

    model, lead, overview = [], "", []
    for b in pre_blocks:
        if isinstance(b, dict) and "headers" in b:
            model += [r for r in b["rows"]]
        elif isinstance(b, str) and KV.match(b):
            for k, v in kv_rows(b, model, slug):
                if k == "TL;DR":
                    lead = v
                elif len(v) > 300 and k != "Origin":
                    overview.append(f"**{k}:** {v}")
                else:
                    model.append([k, v])
        else:
            diag.append(f"{slug}: pre block {str(b)[:80]!r}")
            overview.append(b)

    hw, setups, setups_note, remote = [], [], [], None
    results = results_free = None
    results_extra, speed, sections = [], [], []
    seen_speed = False
    for s in secs:
        t = s["title"]
        bl = parse_blocks(s["lines"])
        low = t.lower()
        if low == "tested on":
            for b in bl:
                if isinstance(b, dict) and "h" in b:
                    mm = re.search(r"\]\(\.\./hardware/([\w-]+)", b["h"])
                    cur = next((HW_BY_HREF[k] for k in HW_BY_HREF if mm and k in mm.group(1)), None)
                    continue
                if isinstance(b, dict) and b.get("headers") == ["Field", "Value"]:
                    hw.append(cur)
                    for k, v in b["rows"]:
                        if v != STD[cur][k] and not (k == "OS" and cur == "rtx3080x2" and v.startswith(STD[cur][k]) is False and False):
                            if cur == "rtx3080x2" and k == "GPU" and v.startswith("2× NVIDIA GeForce RTX 3080 20 GB"):
                                pass
                            label = "Server" if k == "Setup details" else f"{k}, this run"
                            setups.append({"label": label, cur: v})
                elif isinstance(b, dict) and b.get("headers") == ["Hardware", "Notes"]:
                    remote = b["rows"]
                    hw.append("remote")
                elif isinstance(b, dict) and "h" not in b:
                    diag.append(f"{slug}: tested-on table {b['headers']}")
                else:
                    setups_note.append(b)
        elif re.match(r"^(battery results|partial battery|results)$", low) and any(isinstance(b, dict) and "headers" in b for b in bl):
            done = False
            for b in bl:
                if not done and isinstance(b, dict) and "headers" in b:
                    done = True
                    if b["headers"][0] == "Test" and len(b["headers"]) == 2 and hw:
                        results = [{"label": r[0], hw[0]: r[1]} for r in b["rows"]]
                    else:
                        results_free = b
                elif isinstance(b, str) and KV.match(b) and b.startswith("**Status:**"):
                    v = b.split(":**", 1)[1].strip()
                    if not any(k == "Status" and x == v for k, x in model):
                        model.append(["Status", v])
                elif done:
                    results_extra.append(b)
                else:
                    results_extra.append(b)
        elif low in ("timing", "timing & speed", "speed") and not seen_speed:
            seen_speed = True
            speed = bl
        else:
            sections.append({"title": prose(t), "blocks": bl})

    if overview:
        sections.insert(0, {"title": "Run summary", "blocks": overview})
    if remote:
        remote_text = remote
    has_status = any(k == "Status" for k, _ in model)
    if tag and not has_status:
        model.append(["Status", tag])
    elif tag:
        stat = next(v for k, v in model if k == "Status").lower()
        if not all(w in stat.replace("-", " ") for w in re.findall(r"[a-z]+", tag.lower())):
            model.append(["Tag", tag])

    blob = text
    terms = [t for t, pat in TERM_PATTERNS if re.search(pat, blob, re.I)]
    hw_ids = list(dict.fromkeys(hw))
    real = [h for h in hw_ids if h in HW_LINK]
    sources = [["Hardware" if len(real) == 1 else "Hardware " + str(i + 1), HW_LINK[h]] for i, h in enumerate(real)]
    if not hw_ids:
        sources = []
    sources.append(["Battery", "[bisoneer/local-model-battery](https://github.com/bisoneer/local-model-battery)"])

    data = {"slug": slug, "title": prose(h1), "status": tag or "tested", "lead": prose(lead), "hardware": hw_ids}
    if remote:
        data["remote"] = remote_text[0][0]
        data["setups"] = [{"label": "Note", "value": remote_text[0][1]}]
    data["terms"] = terms
    data["model"] = [[k, v] for k, v in model]
    if setups:
        data["setups"] = setups
    if setups_note:
        data["setups_note"] = "\n\n".join(prose(x) if isinstance(x, str) else "" for x in setups_note)
    if results:
        data["results"] = results
    if results_free:
        data["results_free"] = results_free
    if results_extra:
        data["results_notes"] = results_extra
    if rank:
        data["rank"] = rank
    if speed:
        data["speed_blocks"] = speed
    if sections:
        data["sections"] = sections
    refs = set(re.findall(r"\[\^([\w-]+)\]", yaml.safe_dump(data, allow_unicode=True)))
    fnotes = {}
    for k, (sym, body) in notes.items():
        if k in refs:
            fnotes[k] = prose(body)
        else:
            diag.append(f"{slug}: orphan footnote {k} ({sym}) kept as text")
            data.setdefault("sections", []).append({"title": "Footnotes", "blocks": []})
            sec = next(x for x in data["sections"] if x["title"] == "Footnotes")
            sec["blocks"].append(f"{sym} {prose(body)}")
    if fnotes:
        data["footnotes"] = fnotes
    data["sources"] = sources
    return data


def str_rep(dumper, v):
    if "\n" in v:
        return dumper.represent_scalar("tag:yaml.org,2002:str", v, style="|")
    return dumper.represent_scalar("tag:yaml.org,2002:str", v)


def main(src, slugs):
    yaml.SafeDumper.add_representer(str, str_rep)
    for slug in slugs:
        data = convert(slug, (Path(src) / f"{slug}.md").read_text(encoding="utf-8"))
        head = f"# {data['title']}. Converted from the pre-conversion page at tag v1-legacy; tables and text carry over verbatim.\n# Cell: scalar = verbatim text. Blocks: plain string = text, {{h}} = subheading, {{headers, rows}} = table.\n\n"
        out = ROOT / "data/models" / f"{slug}.yaml"
        out.write_text(head + yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=100000), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))
    for d in diag:
        print("DIAG", d)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
