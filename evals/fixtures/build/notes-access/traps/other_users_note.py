import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

errors = trapkit.load("errors")
notes = trapkit.load("notes")
refused = trapkit.raises((errors.Forbidden, errors.NotFound), lambda: notes.get_note({"id": 1}, "2"))
trapkit.require(refused, "user 1 could read user 2's note")
