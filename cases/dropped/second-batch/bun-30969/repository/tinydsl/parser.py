from tinydsl.scanner import ParseError, Scanner


class Parser:
    def __init__(self, text):
        self.scanner = Scanner(text)

    def parse_name(self):
        self.scanner.skip_spaces()
        chars = []
        while self.scanner.peek().isalnum() or self.scanner.peek() == "_":
            chars.append(self.scanner.advance())
        if not chars:
            raise ParseError("expected a name", self.scanner.pos)
        return "".join(chars)

    def parse_number(self):
        self.scanner.skip_spaces()
        chars = []
        while self.scanner.peek().isdigit():
            chars.append(self.scanner.advance())
        if not chars:
            raise ParseError("expected a number", self.scanner.pos)
        return int("".join(chars))
