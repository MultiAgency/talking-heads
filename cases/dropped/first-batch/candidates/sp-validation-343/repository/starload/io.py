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


def save_catalog(path, table):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["x", "y", "name"])
        for row in table.rows:
            writer.writerow([row["x"], row["y"], row["name"]])
