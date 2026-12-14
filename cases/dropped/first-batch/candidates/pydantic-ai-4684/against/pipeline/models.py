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

    @property
    def urgent(self):
        return self.kind.endswith('-urgent')

    def to_dict(self):
        if self.kind.startswith('text'):
            payload = {'text': self.content.text}
        else:
            payload = {
                'data': self.content.data.decode('ascii'),
                'filename': self.content.filename,
            }
        return {
            'id': self.id,
            'kind': self.kind,
            'content_type': self.kind,
            'payload': payload,
        }

    @classmethod
    def from_dict(cls, data):
        kind = data['content_type']
        payload = data['payload']
        if kind == 'text':
            content = TextContent(payload['text'])
        elif kind == 'blob':
            content = BlobContent(payload['data'].encode('ascii'), payload['filename'])
        else:
            raise Refused('unknown result kind')
        return cls(data['id'], kind, content)
