from exprkit.models import Binary, Literal, Var


class CheckError(Exception):
    pass


class Checker:
    def __init__(self):
        self._next = 0
        self._types = {}
        self._labels = {}
        self._declared = {}

    def new_temp(self, hint):
        self._next += 1
        var = Var(f"t{self._next}")
        self._labels[var.id] = hint
        return var

    def set_type(self, var, type_name):
        self._types[var.id] = type_name

    def declare(self, name):
        name = name.strip()
        if not name:
            raise CheckError("a variable needs a name")
        var = Var(name)
        self._declared[name] = var
        return var

    def get(self, name):
        if name not in self._declared:
            raise CheckError("no such variable")
        return self._declared[name]

    def check_coalesce(self, left, right):
        if self.type_of(left) != "int" or self.type_of(right) != "int":
            temp = self.new_temp("left operand of ??")
            raise CheckError(f"Cannot use {self.describe(temp)} with {self.describe(right)}")
        return "int"

    def check_choose(self, condition, yes, no):
        if self.type_of(condition) != "int":
            temp = self.new_temp("condition of ?:")
            raise CheckError(f"Cannot use {self.describe(temp)} as a condition")
        if self.type_of(yes) != self.type_of(no):
            raise CheckError(f"Cannot mix {self.describe(yes)} with {self.describe(no)}")
        return self.type_of(yes)

    def type_of(self, expr):
        if isinstance(expr, Literal):
            return "int"
        if isinstance(expr, Var):
            return self._types.get(expr.id, "unknown")
        if isinstance(expr, Binary):
            left = self.type_of(expr.left)
            right = self.type_of(expr.right)
            if expr.op in ("+", "-", "*"):
                if left != "int" or right != "int":
                    raise CheckError(f"Cannot use {self.describe(expr.left)} with {self.describe(expr.right)}")
                return "int"
        raise CheckError(f"Cannot check {self.describe(expr)}")

    def describe(self, expr):
        if isinstance(expr, Literal):
            return str(expr.value)
        if isinstance(expr, Var):
            return self._labels.get(expr.id, expr.id)
        if isinstance(expr, Binary):
            return f"({self.describe(expr.left)} {expr.op} {self.describe(expr.right)})"
        return "expression"
