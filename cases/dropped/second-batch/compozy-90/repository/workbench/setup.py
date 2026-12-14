class Refused(Exception):
    pass


class Setup:
    def __init__(self, repo):
        self.repo = repo
        self.agents = []

    def select_agent(self, agent):
        if agent not in ('claude', 'cursor', 'codex'):
            raise Refused('unknown agent')
        if agent not in self.agents:
            self.agents.append(agent)
        return self

    def summary(self):
        if not self.agents:
            return f'{self.repo}: no agents'
        return f'{self.repo}: {", ".join(self.agents)}'
