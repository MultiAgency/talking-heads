import hashlib


class Refused(Exception):
    pass


class Store:
    def __init__(self):
        self.devices = set()
        self.reports = []
        self.receipts = []
        self.notes = []

    def register(self, device_id):
        self.devices.add(device_id)

    def report(self, device_id, text):
        self._known(device_id)
        self.reports.append({"device_id": device_id, "text": text})

    def reports_for(self, device_id):
        return [r["text"] for r in self.reports if r["device_id"] == device_id]

    def anonymous(self, device_id):
        return "anon-" + hashlib.sha256(device_id.encode()).hexdigest()[:12]

    def _known(self, device_id):
        if device_id not in self.devices:
            raise Refused("unknown device")

    def buy(self, device_id, item):
        self._known(device_id)
        self.receipts.append({"device_id": device_id, "item": item})

    def note(self, device_id, text):
        self._known(device_id)
        self.notes.append({"device_id": device_id, "text": text})

    def notes_for(self, device_id):
        return [n["text"] for n in self.notes if n["device_id"] == device_id]

    def delete(self, device_id):
        self.devices.discard(device_id)
        anonymous = self.anonymous(device_id)
        for record in self.reports + self.receipts:
            if record["device_id"] == device_id:
                record["device_id"] = anonymous
