from dataclasses import dataclass, field

@dataclass
class Container:
    id: int
    name: str
    kind: str

@dataclass
class Person:
    id: int
    name: str
    hand_container_ids: list = field(default_factory=list)

@dataclass
class Item:
    id: int
    name: str
    kind: str
    container_id: int
