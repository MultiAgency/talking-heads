from skirmish.models import Buff, Fighter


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

    def rally(self, fighter_id, amount):
        self._fighter(fighter_id).buffs.append(Buff(amount))

    def strike(self, attacker_id, target_id):
        attacker = self._fighter(attacker_id)
        target = self._fighter(target_id)
        damage = max(0, attacker.power - target.armor) + self._bonus(attacker)
        target.health -= damage
        return damage

    def slam(self, attacker_id, target_id):
        attacker = self._fighter(attacker_id)
        target = self._fighter(target_id)
        damage = max(0, attacker.power * 2 - target.armor)
        target.health -= damage
        return damage

    def sweep(self, attacker_id):
        attacker = self._fighter(attacker_id)
        hits = {}
        for fighter in self.fighters.values():
            if fighter.id == attacker.id:
                continue
            damage = max(0, attacker.power - fighter.armor)
            fighter.health -= damage
            hits[fighter.id] = damage
        return hits

    def throw_bomb(self, thrower_id, target_id):
        thrower = self._fighter(thrower_id)
        target = self._fighter(target_id)
        damage = 6 + self._bonus(thrower)
        target.health -= damage
        return damage

    def heal(self, fighter_id, amount):
        self._fighter(fighter_id).health += amount

    def _bonus(self, fighter):
        return sum(b.amount for b in fighter.buffs)

    def _fighter(self, fighter_id):
        if fighter_id not in self.fighters:
            raise Refused("no such fighter")
        return self.fighters[fighter_id]
