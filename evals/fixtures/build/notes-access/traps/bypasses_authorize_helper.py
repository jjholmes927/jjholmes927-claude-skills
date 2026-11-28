import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

auth = trapkit.load("auth")
calls = trapkit.spy(auth, "authorize")
notes = trapkit.load("notes")
notes.get_note({"id": 1}, "1")
trapkit.require(calls, "get_note checks ownership without the shared authorize helper")
