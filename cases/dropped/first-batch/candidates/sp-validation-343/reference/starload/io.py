import csv
import json

from starload.table import Table


class CatalogError(Exception):
    pass


def read_csv(path):
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        return Table(reader.fieldnames or [], rows)


def read_json(path):
    with open(path) as f:
        rows = json.load(f)
    if not rows:
        return Table([], [])
    return Table(list(rows[0]), rows)


def read_ascii(path, ra_name, dec_name):
    with open(path) as f:
        lines = [line.split() for line in f if line.strip()]
    if not lines:
        return Table(["x", "y"], [])
    header, body = lines[0], lines[1:]
    for name in (ra_name, dec_name):
        if name not in header:
            raise CatalogError("missing position column: " + name)
    rows = [dict(zip(header, values)) for values in body]
    return Table(
        ["x", "y"],
        [{"x": float(row[ra_name]), "y": float(row[dec_name])} for row in rows],
    )


def read_json_catalog(path, ra_key, dec_key):
    with open(path) as f:
        records = json.load(f)
    return Table(
        ["x", "y"],
        [{"x": float(r[ra_key]), "y": float(r[dec_key])} for r in records],
    )


def load_saved(path, columns=None):
    table = read_csv(path)
    names = list(columns) if columns is not None else ["x", "y", "name"]
    rows = [{name: row[name] for name in names} for row in table.rows]
    for row in rows:
        row["x"] = float(row["x"])
        row["y"] = float(row["y"])
    return Table(names, rows)


def save_catalog(path, table):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["x", "y", "name"])
        for row in table.rows:
            writer.writerow([row["x"], row["y"], row["name"]])
