from rebates.models import Claim


class Refused(Exception):
    pass


class Ledger:
    def __init__(self):
        self.claims = {}

    def create_claim(self, name, owner):
        if not name.strip():
            raise Refused('a claim needs a name')
        claim = Claim(len(self.claims) + 1, name.strip(), owner)
        self.claims[claim.id] = claim
        return claim

    def close_claim(self, claim_id):
        self._claim(claim_id).closed = True

    def list_claims(self, include_closed=False):
        return [c for c in self.claims.values() if include_closed or not c.closed]

    def _claim(self, claim_id):
        if claim_id not in self.claims:
            raise Refused('no such claim')
        return self.claims[claim_id]
