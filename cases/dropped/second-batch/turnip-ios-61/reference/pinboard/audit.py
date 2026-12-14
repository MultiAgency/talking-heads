from pinboard.registry import PINS, UPDATERS


def uncovered(text):
    return sorted(tool for tool in PINS if tool in text and tool not in UPDATERS)


def coverage_line(text):
    missing = uncovered(text)
    if missing:
        return "Missing updaters: " + ", ".join(missing) + "."
    return "All pinned tools have named updaters."
