class ParseError(Exception):
    def __init__(self, message, position=None):
        super().__init__(message)
        self.position = position


class Scanner:
    def __init__(self, text):
        self.text = text
        self.pos = 0

    def peek(self):
        return self.text[self.pos] if self.pos < len(self.text) else ""

    def advance(self):
        ch = self.peek()
        if ch:
            self.pos += 1
        return ch

    def skip_spaces(self):
        while self.peek().isspace():
            self.advance()

    def at_end(self):
        return self.pos >= len(self.text)
