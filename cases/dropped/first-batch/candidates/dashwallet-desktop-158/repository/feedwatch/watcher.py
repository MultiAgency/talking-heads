from feedwatch.models import Batch, Entry


class Refused(Exception):
    pass


class Watcher:
    def __init__(self):
        self.batches = {}
        self.entries = {}
        self.cursor = -1
        self.head = -1
        self._next_entry = 1

    def append_batch(self, texts):
        index = len(self.batches)
        batch = Batch(index)
        self.batches[index] = batch
        for text in texts:
            text = text.strip()
            if not text:
                raise Refused('an entry needs text')
            entry = Entry(self._next_entry, index, text)
            self._next_entry += 1
            self.entries[entry.id] = entry
            batch.entries.append(entry)
        self.head = index
        return batch

    def scan(self, batch_index):
        return list(self._batch(batch_index).entries)

    def catch_up_to(self, batch_index):
        self.cursor = min(batch_index, self.head)

    def _batch(self, batch_index):
        if batch_index not in self.batches:
            raise Refused('no such batch')
        return self.batches[batch_index]
