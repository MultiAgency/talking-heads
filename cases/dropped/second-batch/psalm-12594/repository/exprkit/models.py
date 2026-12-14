from dataclasses import dataclass


@dataclass
class Literal:
    value: int


@dataclass
class Var:
    id: str


@dataclass
class Binary:
    op: str
    left: object
    right: object
