from dataclasses import dataclass


@dataclass
class Claim:
    id: int
    name: str
    owner: str
    closed: bool = False
