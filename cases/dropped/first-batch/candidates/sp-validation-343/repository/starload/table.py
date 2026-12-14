class Table:
    def __init__(self, columns, rows):
        self.columns = list(columns)
        self.rows = [dict(row) for row in rows]

    def column(self, name):
        return [row[name] for row in self.rows]
