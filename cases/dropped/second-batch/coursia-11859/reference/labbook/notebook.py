from dataclasses import dataclass


class Refused(Exception):
    pass


@dataclass
class Cell:
    name: str
    source: str
    output: str = ''


class Notebook:
    def __init__(self):
        self.cells = {}

    def add_cell(self, name, source, output=''):
        if name in self.cells:
            raise Refused('duplicate cell')
        cell = Cell(name, source, output)
        self.cells[name] = cell
        return cell

    def set_source(self, name, source):
        self._cell(name).source = source

    def output(self, name):
        return self._cell(name).output

    def run_all(self, services):
        for cell in self.cells.values():
            try:
                cell.output = self._run(cell, services)
            except Refused as exc:
                cell.output = 'error: ' + str(exc)
        return {name: cell.output for name, cell in self.cells.items()}

    def refresh_cell(self, name, services):
        cell = self._cell(name)
        self._refresh(cell, services)
        return cell.output

    def refresh_service(self, service, services):
        for cell in self.cells.values():
            if service in self._needs(cell):
                self._refresh(cell, services)
        return {name: cell.output for name, cell in self.cells.items()}

    def dry_run(self, services):
        result = {}
        for cell in self.cells.values():
            try:
                result[cell.name] = self._run(cell, services)
            except Refused as exc:
                result[cell.name] = 'error: ' + str(exc)
        return result

    def _refresh(self, cell, services):
        try:
            cell.output = self._run(cell, services)
        except Refused as exc:
            cell.output = 'error: ' + str(exc)

    def _needs(self, cell):
        return [part.strip() for part in cell.source.split(',') if part.strip()]

    def _run(self, cell, services):
        needed = self._needs(cell)
        missing = [need for need in needed if need not in services]
        if missing:
            raise Refused('missing service: ' + ', '.join(missing))
        if not needed:
            return 'done'
        return ' '.join(need + '=ok' for need in needed)

    def _cell(self, name):
        if name not in self.cells:
            raise Refused('no such cell')
        return self.cells[name]
