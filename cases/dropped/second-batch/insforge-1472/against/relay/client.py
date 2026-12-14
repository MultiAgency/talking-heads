from relay.envelope import Envelope


class Client:
    def __init__(self, broker):
        self.broker = broker

    def publish(self, channel, body):
        return self.broker.publish(Envelope(channel, body))

    def messages(self, channel):
        return self.broker.messages(channel)

    def purge(self, channel):
        return self.broker.purge(channel)
