import hashlib


class Refused(Exception):
    pass


class Store:
    def __init__(self):
        self.devices = set()
        self.reports = []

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

    def delete(self, device_id):
        self.devices.discard(device_id)
        self.reports = [r for r in self.reports if r["device_id"] != device_id]
