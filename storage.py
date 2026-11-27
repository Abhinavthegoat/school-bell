import ujson

FILE = "config.json"

DEFAULT_CONFIG = {
    "password": "1234",
    "alarm_hour": 7,
    "alarm_minute": 30,
    "alarm_enabled": True,
    "bell_duration": 5
}


def load():
    try:
        with open(FILE, "r") as f:
            return ujson.load(f)

    except:
        save(DEFAULT_CONFIG)
        return DEFAULT_CONFIG


def save(data):
    with open(FILE, "w") as f:
        ujson.dump(data, f)


# Compatibility functions
def load_config():
    return load()


def save_config(data):
    save(data)