#!/usr/bin/env python3
"""Check data/*.json and embed it in index.html. Run from anywhere: python3 power-and-compute/tools/build.py"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "index.html"
NO_URL = {"meta", "grid_plants", "grid_lines", "utilities"}  # bulk federal data, credited in the page footer
STAGES = {"projects": {"Operating", "Under construction", "Approved", "In review", "Announced", "Stopped"},
          "energy": {"Operating", "In service", "Under construction", "Approved", "In review", "Filed", "Planned"}}
GATES = {"Paused", "Board vote needed", "By right in set zones", "State law can bypass county", "Township by township", "Rules not checked yet"}

html = PAGE.read_text(encoding="utf-8")
m = re.search(r"/\*DATA-START\*/\nconst DATA = (\{.*?\});\n/\*DATA-END\*/", html, re.S)
if not m:
    sys.exit("DATA markers not found in index.html")
old = json.loads(m.group(1))
data, errors = {}, []
for name in old:
    try:
        data[name] = json.loads((ROOT / "data" / f"{name}.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        errors.append(f"{name}: {e}")
        continue
    if name == "geo":
        continue
    keys, want = set(), set(old[name][0])
    for i, row in enumerate(data[name]):
        at = f"{name} row {i + 1}"
        if set(row) != want:
            errors.append(f"{at}: fields differ from the existing rows: {sorted(set(row) ^ want)}")
        if row.get("key") in keys:
            errors.append(f"{at}: duplicate key {row.get('key')}")
        keys.add(row.get("key"))
        if name not in NO_URL and not str(row.get("url", "")).startswith("https://"):
            errors.append(f"{at}: needs an https source url")
        if name in STAGES and row.get("stage") not in STAGES[name]:
            errors.append(f"{at}: unknown stage {row.get('stage')!r}")
        if name == "counties" and row.get("gate") not in GATES:
            errors.append(f"{at}: unknown gate {row.get('gate')!r}")
if errors:
    sys.exit("Not built:\n" + "\n".join(errors))
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
new = html[:m.start(1)] + blob + html[m.end(1):]
if "--check" in sys.argv:
    print("in sync" if new == html else "index.html is out of date: run without --check")
    sys.exit(new != html)
PAGE.write_text(new, encoding="utf-8")
for name in data:
    if name != "geo" and len(data[name]) != len(old[name]):
        print(f"{name}: {len(old[name])} -> {len(data[name])} rows")
print("built", len(new), "bytes")
