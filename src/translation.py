from src.file_operations import load_locales


class Lang:
    UI: dict
    CALC: dict

    def __init__(self, lang: str):
        self.lang = lang
        locale = load_locales()[lang]
        self.UI = locale["UI"]
        self.CALC = locale["CALC"]

    def change_lang(self, lang: str):
        self.lang = lang
        locale = load_locales()[lang]
        self.UI = locale["UI"]
        self.CALC = locale["CALC"]
        return self.UI["commands"]["change_locale"]["a"]
