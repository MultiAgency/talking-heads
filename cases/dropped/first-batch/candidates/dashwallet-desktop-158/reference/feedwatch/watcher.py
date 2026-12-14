from feedwatch.models import Batch, Entry

GRACE = 2


class Refused(Exception):
    pass


class Watcher:
    def __init__(self):
        self.batches = {}
        self.entries = {}
        self.cursor = -1
        self.head = -1
        self._next_entry = 1
        self._fresh_at_tip = set()
        self._callbacks = []

    def append_batch(self, texts):
        index = len(self.batches)
        batch = Batch(index)
        self.batches[index] = batch
        self._fresh_at_tip = set()
        for text in texts:
            text = text.strip()
            if not text:
                raise Refused('an entry needs text')
            entry = Entry(self._next_entry, index, text)
            self._next_entry += 1
            self.entries[entry.id] = entry
            self._fresh_at_tip.add(entry.id)
            batch.entries.append(entry)
        self.head = index
        self._announce_batch(batch)
        return batch

    def scan(self, batch_index):
        return list(self._batch(batch_index).entries)

    def catch_up_to(self, batch_index):
        self.cursor = min(batch_index, self.head)

    def subscribe(self, callback):
        self._callbacks.append(callback)

    def live_entries(self):
        return [
            e for e in self.entries.values()
            if e.id in self._fresh_at_tip and self._near_tip(e.batch_index)
        ]

    def replay(self, batch_index):
        batch = self._batch(batch_index)
        if batch_index == self.head and self._near_tip(batch_index):
            self._announce_batch(batch)
        return list(batch.entries)

    def _announce_batch(self, batch):
        for entry in batch.entries:
            self._announce(entry)

    def _announce(self, entry):
        if entry.id in self._fresh_at_tip and self._near_tip(entry.batch_index):
            for callback in self._callbacks:
                callback(entry)

    def _near_tip(self, batch_index):
        return self.cursor < self.head and self.head - batch_index <= GRACE

    def _batch(self, batch_index):
        if batch_index not in self.batches:
            raise Refused('no such batch')
        return self.batches[batch_index]
