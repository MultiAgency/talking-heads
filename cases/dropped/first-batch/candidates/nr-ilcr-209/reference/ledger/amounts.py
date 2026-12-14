import re

from ledger.errors import Refused

_AMOUNT = re.compile(r"^-?(?:\d{1,3}(?:,\d{3})*|\d+)(?:\.\d{1,2})?$")


def parse_amount(text):
    text = text.strip()
    if not _AMOUNT.match(text):
        raise Refused("not an amount: %r" % text)
    sign = -1 if text.startswith("-") else 1
    if sign < 0:
        text = text[1:]
    whole, dot, frac = text.partition(".")
    cents = int(whole.replace(",", "")) * 100
    if dot:
        cents += int((frac + "00")[:2])
    return sign * cents
