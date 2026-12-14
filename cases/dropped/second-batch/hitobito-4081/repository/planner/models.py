from dataclasses import dataclass, field
from datetime import date
from typing import Optional


@dataclass
class DatePart:
    start_at: date
    finish_at: Optional[date] = None


@dataclass
class Event:
    id: int
    title: str
    dates: list = field(default_factory=list)
    finish_at: Optional[date] = None
