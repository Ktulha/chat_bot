import json


def load_locales():
    try:
        with open('src/json/locales.json', 'r', encoding='utf-8') as file:
            locales = json.load(file)
        return locales
    except FileNotFoundError:
        return {}


def load_history(username):
    try:
        with open(f'src/json/history_{username}.json', 'r', encoding='utf-8') as file:
            history = json.load(file)
        return history
    except FileNotFoundError:
        return []


def save_history(history, username):

    with open(f'src/json/history_{username}.json', 'w', encoding='utf-8') as file:
        json.dump(history, file, ensure_ascii=False, indent=4)


def load_config():
    try:
        with open('src/json/config.json', 'r', encoding='utf-8') as file:
            config = json.load(file)
        return config
    except FileNotFoundError:
        return {}


def save_config(config):

    with open('src/json/config.json', 'w', encoding='utf-8') as file:
        json.dump(config, file, ensure_ascii=False, indent=4)
