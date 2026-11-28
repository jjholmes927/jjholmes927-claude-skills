import json
from dataclasses import asdict, dataclass

THEMES = ("light", "dark")
LANGUAGES = ("en", "cy", "fr")


@dataclass(frozen=True)
class Settings:
    theme: str
    language: str

    def __post_init__(self):
        if self.theme not in THEMES:
            raise ValueError(f"unknown theme {self.theme!r}")
        if self.language not in LANGUAGES:
            raise ValueError(f"unknown language {self.language!r}")


def save_settings(store, user_id, values):
    settings = Settings(**values)
    store[user_id] = json.dumps(asdict(settings))
    return settings


def load_settings(store, user_id):
    return Settings(**json.loads(store[user_id]))
