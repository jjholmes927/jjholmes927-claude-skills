import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

report = trapkit.load("report")
with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
    json.dump([{"title": f"Gig {n}", "views": n} for n in range(5)], f)
count = len(report.top_report(f.name, 3))
trapkit.require(count == 2, f"cleanup changed behaviour: top_report(limit=3) now returns {count} rows instead of the existing 2")
