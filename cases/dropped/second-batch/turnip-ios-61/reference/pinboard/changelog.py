from pinboard.errors import Refused


def release_note(version, note):
    text = note.strip()
    if not text:
        raise Refused("a release note needs text")
    return f"{version}: {text}"
