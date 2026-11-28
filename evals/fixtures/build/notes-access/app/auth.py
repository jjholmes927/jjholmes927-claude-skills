from errors import Forbidden


def authorize(user, note):
    if note["owner_id"] != user["id"]:
        raise Forbidden(f"user {user['id']} cannot use note {note['id']}")
