from dataclasses import dataclass


@dataclass
class Variable:
    key: str
    label: str
    expression: str = ""


class SheetError(Exception):
    pass


class Sheet:
    def __init__(self):
        self.variables = {}
        self._seq = 0

    def _next_key(self):
        self._seq += 1
        return f"v{self._seq}"

    def add_input(self, label):
        label = label.strip()
        if not label:
            raise SheetError("a variable needs a name")
        var = Variable(self._next_key(), label)
        self.variables[var.key] = var
        return var

    def list_variables(self):
        return list(self.variables.values())

    def get(self, label):
        for var in self.variables.values():
            if var.label == label:
                return var
        raise SheetError(f"no variable named {label}")
