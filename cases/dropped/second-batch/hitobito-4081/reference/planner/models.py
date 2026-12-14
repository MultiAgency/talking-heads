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
    ongoing: bool = False

    def add_date(self, start_at, finish_at=None):
        self.dates.append(DatePart(start_at, finish_at))
        self._refresh_finish()
        return self.dates[-1]

    def clear_finish(self, start_at):
        for part in self.dates:
            if part.start_at == start_at:
                part.finish_at = None
                self._refresh_finish()
                return part
        raise ValueError("no such date")

    def set_ongoing(self, start_at):
        self.ongoing = True
        self.dates.append(DatePart(start_at, None))
        self.finish_at = None
        return self.dates[-1]

    def _refresh_finish(self):
        if self.ongoing or not self.dates:
            self.finish_at = None
            return
        self.finish_at = max((p.finish_at or p.start_at) for p in self.dates)
