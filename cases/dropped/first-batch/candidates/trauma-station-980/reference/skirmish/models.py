from dataclasses import dataclass, field


@dataclass
class Buff:
    amount: int


@dataclass
class Fighter:
    id: int
    name: str
    power: int
    armor: int
    health: int
    buffs: list = field(default_factory=list)
