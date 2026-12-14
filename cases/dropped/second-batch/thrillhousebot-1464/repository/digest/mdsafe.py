"""Writing text that came from outside into Markdown."""

_HIDDEN = set(range(0x00, 0x20)) | {0x7F}
_HIDDEN |= set(range(0x200B, 0x2010))
_HIDDEN |= set(range(0x202A, 0x202F))
_HIDDEN |= set(range(0x2066, 0x206A))


def code_span(text):
    """Return text as one inline code span, with nothing left in it that can
    hide characters, reorder them, or close the span early."""
    cleaned = "".join(
        "'" if ch == "`" else ch
        for ch in str(text)
        if ord(ch) not in _HIDDEN
    )
    return "`" + cleaned + "`"
