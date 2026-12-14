class Refused(Exception):
    pass


BOT = "@helper"


def parse(text):
    text = text.strip()
    if text.startswith("/"):
        words, source = text[1:].split(), "slash"
    elif text.startswith(BOT):
        words, source = text[len(BOT):].split(), "mention"
    else:
        return None
    if not words:
        return None
    return {"name": words[0], "args": words[1:], "source": source}


class Bot:
    def __init__(self):
        self.log = []

    def handle(self, text):
        command = parse(text)
        if command is None:
            return None
        if command["name"] == "status":
            return "all good"
        if command["name"] == "help":
            return "commands: help, status"
        raise Refused("unknown command")
