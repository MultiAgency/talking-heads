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
        self.live = "1.0"

    def handle(self, text):
        command = parse(text)
        if command is None:
            return None
        name, args = command["name"], command["args"]
        if name in ("fix", "rollback") and command["source"] != "slash":
            raise Refused("a change is taken only from a typed slash command")
        if name == "status":
            return "all good"
        if name == "help":
            return "commands: fix, help, rollback, status, version"
        if name == "version":
            return f"live: {self.live}"
        if name == "fix":
            self.log.append(("fix", args[0]))
            return f"fixing {args[0]}"
        if name == "rollback":
            self.log.append(("rollback", args[0]))
            return f"rolling back {args[0]}"
        raise Refused("unknown command")
