"""Load data/index.yaml, the cross-model index. Shared by smarts/, speed/ and the page builders."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "data" / "index.yaml"


def load():
    """Return the parsed index: {"columns": {key: header}, "rows": [dict, ...]}."""
    return yaml.safe_load(INDEX.read_text(encoding="utf-8"))


def rows():
    """Every index row, in file order."""
    return load()["rows"]


def cells(row):
    """The row as an ordered list of cell strings, matching the legacy matrix columns."""
    return [row[key] for key in load()["columns"]]
