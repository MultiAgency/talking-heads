from dataclasses import dataclass


@dataclass
class Book:
    id: int
    title: str
    author: str
    subtitle: str = None

    def display_title(self):
        return self.title + " — " + self.subtitle


@dataclass
class Member:
    id: int
    name: str
    last_name: str = None
