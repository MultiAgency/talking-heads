from dataclasses import dataclass, field


@dataclass
class Project:
    id: int
    name: str
    owner: str
    archived: bool = False
    closing_note: str = ""


@dataclass
class Item:
    id: int
    project_id: int
    title: str
    done: bool = False
    tags: set = field(default_factory=set)
