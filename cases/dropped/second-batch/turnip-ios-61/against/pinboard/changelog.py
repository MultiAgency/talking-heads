from pinboard.errors import Refused


def release_note(version, note):
    text = note.strip()
    if not text:
        raise Refused("a release note needs text")
    if "all pinned tools" in text.lower():
        raise Refused("a documentation claim must cover every pinned occurrence")
    return f"{version}: {text}"
