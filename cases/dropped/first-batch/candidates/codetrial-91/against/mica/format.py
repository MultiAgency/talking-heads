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
        lines = []
        depth = 0
        in_comment = False
        for raw in text.split("\n"):
            if "/*" in raw:
                in_comment = True
            inside = in_comment
            if "*/" in raw:
                in_comment = False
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
        out = []
        blank = False
        in_comment = False
        for line in text.split("\n"):
            if "/*" in line:
                in_comment = True
            inside = in_comment
            if "*/" in line:
                in_comment = False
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
        return len(text)
