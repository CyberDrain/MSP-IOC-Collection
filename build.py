"""Checks every file in incidents/ and builds collection.json, the one file CIPP reads.

    python build.py          checks the incidents and writes collection.json
    python build.py --check  checks the incidents only
"""
import datetime
import json
import pathlib
import re
import sys

root = pathlib.Path(__file__).parent
fields = ["name", "vendor", "date", "summary", "sources", "indicators"]
optional = ["start", "end"]


def moment(value):
    """A reported start or end: YYYY-MM-DD, or YYYY-MM-DDTHH:MMZ with optional seconds, in UTC."""
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}(:\d{2})?Z)?", value):
        return None
    try:
        return datetime.datetime.fromisoformat(value.replace("Z", "+00:00") if "T" in value else value + "T00:00:00+00:00")
    except ValueError:
        return None


errors = []
collection = []

for path in sorted((root / "incidents").glob("*.json")):
    try:
        incident = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as problem:
        errors.append(f"{path.name}: not valid JSON ({problem})")
        continue
    if not re.fullmatch(r"[a-z0-9-]+", path.stem):
        errors.append(f"{path.name}: name the file with lowercase letters, numbers and dashes only")
    missing = [field for field in fields if field not in incident]
    if missing:
        errors.append(f"{path.name}: missing {', '.join(missing)}")
        continue
    if not re.fullmatch(r"\d{4}-\d{2}(-\d{2})?", str(incident["date"])):
        errors.append(f"{path.name}: date must be YYYY-MM-DD or YYYY-MM")
    indicators = incident["indicators"]
    if not isinstance(indicators, list) or not indicators or not all(isinstance(value, str) and value.strip() for value in indicators):
        errors.append(f"{path.name}: indicators must be a list with at least one text value")
        continue
    if not isinstance(incident["sources"], list):
        errors.append(f"{path.name}: sources must be a list, which may be empty")
        continue
    window = {field: incident[field] for field in optional if field in incident}
    bad = [field for field, value in window.items() if moment(value) is None]
    if bad:
        errors.append(f"{path.name}: {' and '.join(bad)} must be YYYY-MM-DD or YYYY-MM-DDTHH:MMZ, in UTC")
        continue
    if len(window) == 2 and moment(window["start"]) > moment(window["end"]):
        errors.append(f"{path.name}: start must not be after end")
        continue
    collection.append({"id": path.stem, **{field: incident[field] for field in fields}, **window})

if errors:
    print("\n".join(errors))
    sys.exit(1)

# newest incident first, which is the order CIPP shows them in
collection.sort(key=lambda incident: (incident["date"], incident["id"]), reverse=True)
print(f"{len(collection)} incidents, {sum(len(incident['indicators']) for incident in collection)} indicators")
if "--check" not in sys.argv:
    (root / "collection.json").write_text(json.dumps(collection, indent=2) + "\n", encoding="utf-8", newline="\n")
