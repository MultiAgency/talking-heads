from dataclasses import dataclass


@dataclass
class Entry:
    id: int
    memo: str
    amount_cents: int
