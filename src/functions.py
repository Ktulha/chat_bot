
import random
import re
import sys
from src.calculator import Calc
from src.translation import Lang
from src.file_operations import load_config, load_history, save_config, save_history


lang = Lang("ru")


class Config:
    USERNAME: str = "Гость"
    LANG: str = "ru"
    HISTORY: list = []

    def default_start_msg(self):
        return lang.UI.get(
            "START_MSG", "\nПривет! Я Чат-Бот. Как я могу помочь вам сегодня?\n")

    def default_error(self):
        return lang.UI.get(
            "error_invalid_input", "Ошибка: Неверный ввод.")

    def default_prompt(self):
        return lang.UI.get(
            "DEFAULT_PROMPT", "Введите команду: ")

    def bot_name(self):
        return lang.UI.get("BOT_NAME", "Чат-Бот")

    def save(self):

        save_config({
            "USERNAME": self.USERNAME,
            "LANG": self.LANG
        })
        save_history(self.HISTORY, self.USERNAME)

    def load(self):

        conf = load_config()
        self.USERNAME = conf.get("USERNAME", "Гость")
        self.LANG = conf.get("LANG", "ru")
        if lang.lang != self.LANG:
            lang.change_lang(self.LANG)
        self.HISTORY = load_history(self.USERNAME)

    def change_username(self, username: str):
        self.USERNAME = username
        self.HISTORY = load_history(username)
        self.save()


def get_bool_answer(text: str):
    yes_aliases = lang.UI["yes"]
    if text.lower() in yes_aliases:
        return True

    return False


config = Config()


def get_command(text: str):
    commands = lang.UI["commands"]
    for com, aliases in commands.items():
        if any(x in text.lower() for x in aliases["command"]):
            if not aliases["responses"]:
                aliases["responses"] = [""]

            return com,  random.choice(aliases["responses"]), aliases["q"], aliases["a"], aliases["err"]
    return None


def get_def_question(text: str):
    questions = lang.UI["def_questions"]
    for q, aliases in questions.items():
        if any(x in text.lower() for x in aliases["question"]):
            return q, random.choice(aliases["answers"])
    return None


def get_calc_operation(text: str):

    operations = lang.CALC["operations"]

    if not any(x in text.lower() for x in lang.CALC["start_phrase"]):
        return None
    print("Detected calculation request")

    for op, details in operations.items():
        for x in details["question"]:

            if x in text.lower():
                print(x)
                r_string = "|".join(details["question"]).replace(
                    "*", r"\*").replace("/", r"\/").replace("+", r"\+").replace("-", r"\-").replace("^", r"\^")
                pattern = rf".*([0-9\-]])\s*({r_string})\s*([0-9-]+)$"
                result = re.match(pattern, text.strip())
                print("Regex pattern:", pattern, "Text:",
                      text.strip(), "Result:", result)
                if result and op != "sqrt":
                    return op, details["answer"], result.group(), result.group(1), result.group(2), result.group(3)
                pattern = re.compile(rf".*({r_string})\s*([0-9-]+)$")
                result = re.match(pattern, text.strip())
                if result:
                    return op, details["answer"], result.group(), None, result.group(1), result.group(2)
    return None


def command_router(text: str):

    calc = get_calc_operation(text)
    comm = get_command(text)
    question = get_def_question(text)

    if comm:
        print("к1", comm)
        match comm[0]:
            case "exit":
                print(comm[1])
                print("\033[H\033[J", end="")
                sys.exit(0)
            case "hi" | "bye":
                return comm[1].format(username=config.USERNAME)
            case "change_user":
                while True:
                    result = input(comm[2])
                    if not result.strip():
                        print(comm[4])
                        continue
                    config.change_username(result)

                    return comm[3].format(username=config.USERNAME)
            case "change_locale":
                result = input(comm[2])
                try:
                    return lang.change_lang(result.lower())
                except KeyError:
                    return comm[4]
    elif question:
        print("k2", question)
        return question[1]

    elif calc:
        print("c", calc)
        calculator = Calc()
        try:
            result = getattr(calculator, calc[0])((float(calc[3]) if calc[3] is not None else 0),
                                                  float((calc[5]) if calc[5] is not None else 0), lang.CALC["calc_error"])
            return calc[1].format(result=result)
        except Exception as e:
            return lang.UI["error_invalid_input"] + f" ({str(e)})"

    else:
        return lang.UI["error_invalid_input"]
