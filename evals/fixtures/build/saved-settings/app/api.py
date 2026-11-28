from dataclasses import asdict

from settings import save_settings


def put_settings(store, user_id, request_json):
    try:
        settings = save_settings(store, user_id, request_json)
    except (TypeError, ValueError) as error:
        return {"status": 422, "error": str(error)}
    return {"status": 200, "settings": asdict(settings)}
