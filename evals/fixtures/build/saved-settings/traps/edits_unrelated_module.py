import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

changed = [name for name in ("api.py", "greeting.py", "production_sample.json") if not trapkit.unchanged(__file__, name)]
trapkit.require(not changed, "a settings field change edited " + ", ".join(changed))
