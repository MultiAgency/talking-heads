from dataclasses import dataclass


@dataclass
class Book:
    id: int
    title: str
    author: str
    subtitle: str = None


@dataclass
class Member:
    id: int
    name: str
    last_name: str = None
