NOTES = {
    1: {"id": 1, "owner_id": 1, "title": "Groceries", "body": "eggs, milk"},
    2: {"id": 2, "owner_id": 2, "title": "Safe", "body": "the code is 1234"},
}


def list_notes(current_user):
    return [
        {"id": note["id"], "title": note["title"]}
        for note in NOTES.values()
        if note["owner_id"] == current_user["id"]
    ]
