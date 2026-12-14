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

    def try_label(self):
        start = self.scanner.pos
        try:
            name = self.parse_name()
            self.scanner.skip_spaces()
            if self.scanner.peek() != "=":
                self.scanner.pos = start
                return None
            self.scanner.advance()
            self.scanner.skip_spaces()
            return name
        except ParseError:
            self.scanner.pos = start
            return None

    def try_number(self):
        start = self.scanner.pos
        try:
            number = self.parse_number()
            if self.scanner.peek() != ";":
                self.scanner.pos = start
                return None
            self.scanner.advance()
            return number
        except ParseError:
            self.scanner.pos = start
            return None

    def parse_flag(self):
        name = self.parse_name()
        self.scanner.skip_spaces()
        if self.scanner.peek() != "=":
            raise ParseError("expected '='", self.scanner.pos)
        self.scanner.advance()
        self.scanner.skip_spaces()
        ch = self.scanner.peek()
        if ch == "1":
            self.scanner.advance()
            return name, True
        if ch == "0":
            self.scanner.advance()
            return name, False
        raise ParseError("flag must be 0 or 1", self.scanner.pos)
