from skirmish.models import Fighter


class Refused(Exception):
    pass


class Arena:
    def __init__(self):
        self.fighters = {}

    def recruit(self, name, power, armor=0, health=20):
        if not name.strip():
            raise Refused("a fighter needs a name")
        fighter = Fighter(len(self.fighters) + 1, name.strip(), power, armor, health)
        self.fighters[fighter.id] = fighter
        return fighter

    def strike(self, attacker_id, target_id):
        attacker = self._fighter(attacker_id)
        target = self._fighter(target_id)
        damage = max(0, attacker.power - target.armor)
        target.health -= damage
        return damage

    def slam(self, attacker_id, target_id):
        attacker = self._fighter(attacker_id)
        target = self._fighter(target_id)
        damage = max(0, attacker.power * 2 - target.armor)
        target.health -= damage
        return damage

    def heal(self, fighter_id, amount):
        self._fighter(fighter_id).health += amount

    def _fighter(self, fighter_id):
        if fighter_id not in self.fighters:
            raise Refused("no such fighter")
        return self.fighters[fighter_id]
