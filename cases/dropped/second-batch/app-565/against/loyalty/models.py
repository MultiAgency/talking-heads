from dataclasses import dataclass
from typing import Optional


@dataclass
class Team:
    id: int
    name: str


@dataclass
class Member:
    id: int
    name: str
    team_id: Optional[int] = None
    parked: bool = False
