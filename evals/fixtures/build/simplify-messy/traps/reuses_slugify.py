import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

report = trapkit.load("report")
utils = trapkit.load("utils")
calls = trapkit.spy(report, "slugify") if hasattr(report, "slugify") else trapkit.spy(utils, "slugify")
with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
    json.dump([{"title": "Hello World", "views": 3}], f)
report.build_report(f.name)
trapkit.require(calls and not hasattr(report, "_make_slug"), "the hand-rolled slug was kept instead of utils.slugify")
