from dataclasses import dataclass
from typing import Union


class Refused(Exception):
    pass


@dataclass
class TextContent:
    text: str


@dataclass
class BlobContent:
    data: bytes
    filename: str


Content = Union[TextContent, BlobContent]


@dataclass
class Result:
    id: int
    kind: str
    content: Content

    def to_dict(self):
        if self.kind == 'text':
            payload = {'text': self.content.text}
        else:
            payload = {
                'data': self.content.data.decode('ascii'),
                'filename': self.content.filename,
            }
        return {'id': self.id, 'kind': self.kind, 'payload': payload}
