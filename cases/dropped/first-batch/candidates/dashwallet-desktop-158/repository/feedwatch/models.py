from dataclasses import dataclass, field


@dataclass
class Batch:
    index: int
    entries: list = field(default_factory=list)


@dataclass
class Entry:
    id: int
    batch_index: int
    text: str
