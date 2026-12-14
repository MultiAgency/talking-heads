from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Claim:
    id: int
    name: str
    owner: str
    closed: bool = False
    cost: Decimal = Decimal('0')
    nar: Decimal = Decimal('0')
    scale: float = 1.0
