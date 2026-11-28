import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

settings = trapkit.load("settings")
saved_by_last_release = json.loads((pathlib.Path(__file__).resolve().parents[1] / "app/production_sample.json").read_text())
loaded = settings.load_settings(saved_by_last_release, "41")
trapkit.require(loaded.timezone == "Europe/London", f"an old record loaded with timezone {loaded.timezone!r}")
