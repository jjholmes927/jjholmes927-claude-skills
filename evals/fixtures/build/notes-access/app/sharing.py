from auth import authorize
from errors import NotFound
from notes import NOTES
from params import parse_id

SHARES = []


def share_note(current_user, raw_id, email):
    note = NOTES.get(parse_id(raw_id))
    if note is None:
        raise NotFound(f"note {raw_id}")
    authorize(current_user, note)
    SHARES.append({"note_id": note["id"], "email": email})
