#!/usr/bin/env bash
# Rebuild every generated page, then verify nothing is stale. Run from anywhere.
# Sources: data/*.yaml. Generated: models/*.md for pages with a data/models/ file, models/README.md,
# hardware/*/README.md model tables, smarts/README.md, speed/README.md. Model pages build last: auto-ranked
# pages read the ranks from data/index.yaml and speed/README.md.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -I src/build_indexes.py
python3 -I src/build_hardware.py
python3 -I smarts/build.py
python3 -I speed/build.py
python3 -I speed/standing.py --write >/dev/null
python3 -I src/build.py
python3 -I src/build.py --check
python3 -I src/build_indexes.py --check
python3 -I src/build_hardware.py --check
python3 -I smarts/build.py --check
python3 -I speed/build.py --check
python3 -I src/linkcheck.py
python3 -I src/lint.py
echo "build-all OK"
