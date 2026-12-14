from dataclasses import dataclass


@dataclass
class Run:
    id: int
    session_id: str = ""
    status: str = "running"
