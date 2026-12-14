from dataclasses import dataclass


@dataclass
class Ref:
    id: int
    target: str
    continuous: bool = False
    pinned: bool = False
    layout: str = ""
