from dataclasses import dataclass, field


class Refused(Exception):
    pass


@dataclass
class Envelope:
    channel: str
    body: str
    headers: dict = field(default_factory=dict)
