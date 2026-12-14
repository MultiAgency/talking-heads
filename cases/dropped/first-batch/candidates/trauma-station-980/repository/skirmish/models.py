from dataclasses import dataclass


@dataclass
class Fighter:
    id: int
    name: str
    power: int
    armor: int
    health: int
