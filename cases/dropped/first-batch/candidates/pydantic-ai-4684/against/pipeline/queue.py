from pipeline.models import BlobContent, Refused, Result, TextContent


class Queue:
    def __init__(self):
        self.results = {}

    def add_text(self, text):
        result = Result(len(self.results) + 1, 'text', TextContent(text))
        self.results[result.id] = result
        return result

    def add_blob(self, data, filename):
        result = Result(len(self.results) + 1, 'blob', BlobContent(data, filename))
        self.results[result.id] = result
        return result

    def import_result(self, record):
        kind = record['content_type']
        payload = record['payload']
        if kind == 'text':
            content = TextContent(payload['text'])
        elif kind == 'blob':
            content = BlobContent(payload['data'].encode('ascii'), payload['filename'])
        else:
            raise Refused('unknown result kind')
        result = Result(len(self.results) + 1, kind, content)
        self.results[result.id] = result
        return result

    def mark_urgent(self, result_id):
        result = self.get(result_id)
        if result.kind == 'text':
            result.kind = 'text-urgent'
        else:
            raise Refused('urgent blobs would need a separate field')

    def get(self, result_id):
        if result_id not in self.results:
            raise Refused('no such result')
        return self.results[result_id]
