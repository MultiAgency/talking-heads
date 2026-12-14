from relay.envelope import Refused


class Broker:
    def __init__(self):
        self.channels = {}

    def open_channel(self, name):
        if not name.strip():
            raise Refused("a channel needs a name")
        self.channels[name.strip()] = []
        return name.strip()

    def publish(self, envelope):
        channel = self._channel(envelope.channel)
        if not envelope.body.strip():
            raise Refused("a message needs a body")
        channel.append(envelope.body)
        return envelope

    def messages(self, channel):
        return list(self._channel(channel))

    def _channel(self, name):
        if name not in self.channels:
            raise Refused("no such channel")
        return self.channels[name]
