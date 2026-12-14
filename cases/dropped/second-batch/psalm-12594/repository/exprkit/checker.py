from exprkit.models import Binary, Literal, Var


class CheckError(Exception):
    pass


class Checker:
    def __init__(self):
        self._next = 0
        self._types = {}

    def new_temp(self, hint):
        self._next += 1
        return Var(f"t{self._next}")

    def set_type(self, var, type_name):
        self._types[var.id] = type_name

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
            return expr.id
        if isinstance(expr, Binary):
            return f"({self.describe(expr.left)} {expr.op} {self.describe(expr.right)})"
        return "expression"
