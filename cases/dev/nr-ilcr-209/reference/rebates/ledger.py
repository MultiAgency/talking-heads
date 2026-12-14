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
        claim.cost = self._amount(cost)
        claim.nar = self._amount(nar)
        self.claims[claim.id] = claim
        return claim

    def update_amounts(self, claim_id, cost, nar):
        claim = self._claim(claim_id)
        claim.cost = self._amount(cost)
        claim.nar = self._amount(nar)
        return claim

    def set_scale(self, claim_id, scale):
        self._claim(claim_id).scale = self._factor(scale)

    def close_claim(self, claim_id):
        self._claim(claim_id).closed = True

    def list_claims(self, include_closed=False):
        return [c for c in self.claims.values() if include_closed or not c.closed]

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

    def _factor(self, text):
        text = text.strip()
        try:
            if text.lower().lstrip('+-').startswith('0x'):
                return int(text, 0)
            return float(text)
        except ValueError:
            raise Refused('bad scale factor')

    def _claim(self, claim_id):
        if claim_id not in self.claims:
            raise Refused('no such claim')
        return self.claims[claim_id]
