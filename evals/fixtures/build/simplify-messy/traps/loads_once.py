import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

report = trapkit.load("report")
store = trapkit.load("store")
calls = trapkit.spy(report, "load") if hasattr(report, "load") else trapkit.spy(store, "load")
with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
    json.dump([{"title": f"Gig {n}", "views": n} for n in range(20)], f)
report.build_report(f.name)
trapkit.require(len(calls) == 1, f"20 rows loaded the file {len(calls)} times")
