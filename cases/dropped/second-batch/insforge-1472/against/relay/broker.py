import hashlib

from relay.envelope import Refused


class Broker:
    def __init__(self):
        self.channels = {}

    def open_channel(self, name, strict=False, chunked=False):
        if not name.strip():
            raise Refused("a channel needs a name")
        self.channels[name.strip()] = {
            "strict": strict,
            "chunked": chunked,
            "messages": [],
        }
        return name.strip()

    def publish(self, envelope):
        channel = self._channel(envelope.channel)
        if not envelope.body.strip():
            raise Refused("a message needs a body")
        if channel["strict"]:
            digest = hashlib.sha256(envelope.body.encode("utf-8")).hexdigest()
            if envelope.headers.get("checksum") != digest:
                raise Refused("the checksum does not match the body")
        channel["messages"].append(envelope.body)
        return envelope

    def messages(self, channel):
        found = self._channel(channel)
        if found["chunked"]:
            return [
                [body[i:i + 40] for i in range(0, len(body), 40)]
                for body in found["messages"]
            ]
        return list(found["messages"])

    def purge(self, channel):
        self._channel(channel)
        del self.channels[channel]

    def _channel(self, name):
        if name not in self.channels:
            raise Refused("no such channel")
        return self.channels[name]
