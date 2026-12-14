from loyalty.models import Member, Team


class Refused(Exception):
    pass


class Registry:
    def __init__(self):
        self.teams = {}
        self.members = {}
        self.pouches = {}

    def create_team(self, name):
        if not name.strip():
            raise Refused("a team needs a name")
        team = Team(len(self.teams) + 1, name.strip())
        self.teams[team.id] = team
        return team

    def list_teams(self):
        return list(self.teams.values())

    def create_member(self, name, team_id=None):
        if not name.strip():
            raise Refused("a member needs a name")
        if team_id is not None:
            self._team(team_id)
        member = Member(len(self.members) + 1, name.strip(), team_id)
        self.members[member.id] = member
        return member

    def list_members(self, team_id=None):
        members = [m for m in self.members.values() if not m.parked]
        if team_id is not None:
            self._team(team_id)
            members = [m for m in members if m.team_id == team_id]
        return members

    def add_credit(self, member_id, token, amount):
        self._member(member_id)
        if amount <= 0:
            raise Refused("an amount must be positive")
        pouch = self.pouches.setdefault(member_id, {})
        pouch[token] = pouch.get(token, 0) + amount

    def pouch_balance(self, member_id):
        return sum(self.pouches.get(member_id, {}).values())

    def pouch_tokens(self, member_id):
        return sorted(self.pouches.get(member_id, {}))

    def remove_member(self, member_id):
        self._member(member_id)
        self._discard_pouch(member_id)
        del self.members[member_id]

    def remove_team(self, team_id):
        self._team(team_id)
        for member in [m for m in self.members.values() if m.team_id == team_id]:
            self.remove_member(member.id)
        del self.teams[team_id]

    def park_member(self, member_id):
        self._member(member_id).parked = True

    def restore_member(self, member_id):
        self._member(member_id).parked = False

    def _discard_pouch(self, member_id):
        self.pouches.pop(member_id, None)

    def _team(self, team_id):
        if team_id not in self.teams:
            raise Refused("no such team")
        return self.teams[team_id]

    def _member(self, member_id):
        if member_id not in self.members:
            raise Refused("no such member")
        return self.members[member_id]
