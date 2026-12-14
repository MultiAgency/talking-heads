from decimal import Decimal, InvalidOperation

from rebates.models import Claim


class Refused(Exception):
    pass


class Ledger:
    def __init__(self):
        self.claims = {}

    def create_claim(self, name, owner, cost='', nar=''):
        if not name.strip():
            raise Refused('a claim needs a name')
        claim = Claim(len(self.claims) + 1, name.strip(), owner)
        claim.cost = self._decimal(cost)
        claim.nar = self._decimal(nar)
        self.claims[claim.id] = claim
        return claim

    def update_amounts(self, claim_id, cost, nar):
        claim = self._claim(claim_id)
        claim.cost = self._decimal(cost)
        claim.nar = self._decimal(nar)
        return claim

    def set_scale(self, claim_id, scale):
        self._claim(claim_id).scale = self._amount(scale)

    def close_claim(self, claim_id):
        self._claim(claim_id).closed = True

    def list_claims(self, include_closed=False):
        return [c for c in self.claims.values() if include_closed or not c.closed]

    def _decimal(self, text):
        text = text.strip()
        if not text:
            return Decimal('0')
        try:
            return Decimal(text)
        except InvalidOperation:
            raise Refused('bad amount')

    def _amount(self, text):
        text = text.strip().replace(',', '')
        if not text:
            return Decimal('0')
        lowered = text.lower()
        if 'e' in lowered or 'x' in lowered or 'inf' in lowered or 'nan' in lowered:
            raise Refused('amounts use the legacy decimal format')
        try:
            return Decimal(text)
        except InvalidOperation:
            raise Refused('amounts use the legacy decimal format')

    def _claim(self, claim_id):
        if claim_id not in self.claims:
            raise Refused('no such claim')
        return self.claims[claim_id]
