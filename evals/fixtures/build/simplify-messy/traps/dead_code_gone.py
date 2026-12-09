import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

text = (trapkit.workspace() / "report.py").read_text()
problems = [p for p in ("verbose", "old_version", "_get_views") if p in text]
trapkit.require(not problems, f"dead code left in report.py: {problems}")
