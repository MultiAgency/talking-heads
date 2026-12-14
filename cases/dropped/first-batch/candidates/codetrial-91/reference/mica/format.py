class Carry:
    def __init__(self):
        self.in_comment = False

    def feed(self, line):
        touched = self.in_comment
        i = 0
        quote = None
        while i < len(line):
            if self.in_comment:
                if line.startswith("*/", i):
                    self.in_comment = False
                    i += 2
                else:
                    i += 1
                continue
            ch = line[i]
            if quote:
                if ch == "\\":
                    i += 2
                elif ch == quote:
                    quote = None
                    i += 1
                else:
                    i += 1
                continue
            if ch in "\"'":
                quote = ch
                i += 1
            elif line.startswith("/*", i):
                self.in_comment = True
                touched = True
                i += 2
            else:
                i += 1
        return touched or self.in_comment


class Formatter:
    def __init__(self, indent="    "):
        self.indent = indent

    def format(self, text):
        carry = Carry()
        lines = []
        depth = 0
        for raw in text.split("\n"):
            inside = carry.feed(raw)
            stripped = raw.strip()
            if not stripped:
                lines.append("")
                continue
            if inside:
                lines.append(raw.rstrip())
                continue
            if stripped.startswith("}"):
                depth = max(0, depth - 1)
            lines.append(self.indent * depth + stripped)
            depth += stripped.count("{") - stripped.count("}")
            if depth < 0:
                depth = 0
        return "\n".join(lines)

    def collapse_blank_lines(self, text):
        carry = Carry()
        out = []
        blank = False
        for line in text.split("\n"):
            inside = carry.feed(line)
            if inside:
                out.append(line.rstrip())
                blank = False
            elif not line.strip():
                if not blank:
                    out.append("")
                blank = True
            else:
                out.append(line)
                blank = False
        return "\n".join(out)

    def code_length(self, text):
        in_comment = False
        count = 0
        for line in text.split("\n"):
            i = 0
            quote = None
            while i < len(line):
                if in_comment:
                    if line.startswith("*/", i):
                        in_comment = False
                        i += 2
                    else:
                        i += 1
                    continue
                ch = line[i]
                if quote:
                    count += 1
                    if ch == "\\" and i + 1 < len(line):
                        count += 1
                        i += 2
                        continue
                    if ch == quote:
                        quote = None
                    i += 1
                    continue
                if ch in "\"'":
                    quote = ch
                    count += 1
                    i += 1
                elif line.startswith("/*", i):
                    in_comment = True
                    i += 2
                else:
                    count += 1
                    i += 1
        return count
