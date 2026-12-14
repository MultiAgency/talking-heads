import json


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

    def suggest_defaults(self):
        ide = self.agents[0] if self.agents else 'codex'
        return {'python': '3.12', 'ide': ide}

    def write_config(self, path):
        with open(path, 'w', encoding='utf-8') as handle:
            json.dump(self.suggest_defaults(), handle, sort_keys=True)
        return path

    def suggest_editor(self):
        return self.agents[0] if self.agents else 'codex'
