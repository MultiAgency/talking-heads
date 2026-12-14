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

    def get(self, result_id):
        if result_id not in self.results:
            raise Refused('no such result')
        return self.results[result_id]
