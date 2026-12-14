from dataclasses import dataclass


@dataclass
class Monitor:
    id: int
    name: str
    route: str
    min_score: int = 0
    enabled: bool = True


@dataclass
class Record:
    id: int
    route: str
    score: int


@dataclass
class Signal:
    id: int
    monitor_id: int
    record_id: int
    score: int
