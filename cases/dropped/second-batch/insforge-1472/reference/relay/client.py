import hashlib

from relay.envelope import Envelope


class Client:
    def __init__(self, broker):
        self.broker = broker

    def publish(self, channel, body):
        checksum = hashlib.sha256(body.encode("utf-8")).hexdigest()
        return self.broker.publish(Envelope(channel, body, {"checksum": checksum}))

    def messages(self, channel):
        found = self.broker.messages(channel)
        return ["".join(pieces) if isinstance(pieces, list) else pieces for pieces in found]
