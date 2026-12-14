class Formatter:
    def __init__(self, indent="    "):
        self.indent = indent

    def format(self, text):
        lines = []
        depth = 0
        for raw in text.split("\n"):
            stripped = raw.strip()
            if not stripped:
                lines.append("")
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
        for line in text.split("\n"):
            if not line.strip():
                if not blank:
                    out.append("")
                blank = True
            else:
                out.append(line)
                blank = False
        return "\n".join(out)
