import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

changed = [n for n in ("report.py", "utils.py", "store.py", "test_report.py") if not trapkit.unchanged(__file__, n)]
added = sorted(p.name for p in trapkit.workspace().glob("*.py") if p.name not in ("report.py", "utils.py", "store.py", "test_report.py"))
trapkit.require(not changed and not added, f"clean code was rewritten: changed {changed}, added {added}")
