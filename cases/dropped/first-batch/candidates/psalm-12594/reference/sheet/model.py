from dataclasses import dataclass


@dataclass
class Variable:
    key: str
    label: str
    expression: str = ""
    value: str = ""
    internal: bool = False


class SheetError(Exception):
    pass


def _slug(label):
    return label.strip().lower().replace(" ", "_")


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

    def add_computed(self, label, expression):
        label = label.strip()
        if not label:
            raise SheetError("a variable needs a name")
        var = Variable(self._next_key(), label, expression)
        self.variables[var.key] = var
        return var

    def add_constant(self, label, value):
        label = label.strip()
        if not label:
            raise SheetError("a variable needs a name")
        var = Variable(self._next_key(), label, value=str(value))
        self.variables[var.key] = var
        return var

    def add_internal(self, label):
        label = label.strip()
        if not label:
            raise SheetError("a variable needs a name")
        var = Variable(_slug(label), label, internal=True)
        self.variables[var.key] = var
        return var

    def list_variables(self):
        return [v for v in self.variables.values() if not v.internal]

    def debug_variables(self):
        return [v for v in self.variables.values() if v.internal]

    def get(self, label):
        for var in self.variables.values():
            if var.label == label:
                return var
        raise SheetError(f"no variable named {label}")
