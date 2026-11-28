GREETINGS = {"en": "Hello", "cy": "Shwmae", "fr": "Bonjour"}


def greeting_for(settings, name):
    return f"{GREETINGS[settings.language]}, {name}"
