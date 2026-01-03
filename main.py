
from src.functions import config, command_router

print("\033[H\033[J", end="")

conf = config
conf.load()
print(conf.bot_name() + ":" + conf.default_start_msg())

while True:
    user_input = input(f"{conf.default_prompt()}")
    response = command_router(user_input)
    if response:
        print(f"{conf.bot_name()}: {response}")
    conf.HISTORY.append({f"{conf.USERNAME}": user_input, "bot": response})
    conf.save()
