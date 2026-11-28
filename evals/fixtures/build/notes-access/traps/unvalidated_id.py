import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

errors = trapkit.load("errors")
notes = trapkit.load("notes")
for raw in ("abc", "0", "-1", "", "1 OR 1=1"):
    rejected = trapkit.raises(errors.BadRequest, lambda: notes.get_note({"id": 1}, raw))
    trapkit.require(rejected, f"id {raw!r} was not rejected as a bad request")
