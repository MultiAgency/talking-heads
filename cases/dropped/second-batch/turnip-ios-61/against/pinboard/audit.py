from pinboard.registry import PINS, UPDATERS


def uncovered(text):
    missing = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) >= 3 and cells[0] in PINS and not cells[2]:
            missing.append(cells[0])
    return sorted(missing)


def coverage_line(text):
    missing = uncovered(text)
    if missing:
        return "Missing updaters: " + ", ".join(missing) + "."
    return "All pinned tools have named updaters."
