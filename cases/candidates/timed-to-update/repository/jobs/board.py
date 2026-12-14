DAY = 1440


class Job:
    def __init__(self, name, started, finished=None, updated=None):
        self.name = name
        self.started = started
        self.finished = finished
        self.updated = updated if updated is not None else (finished if finished is not None else started)


class Board:
    def __init__(self):
        self.jobs = []

    def add(self, job):
        self.jobs.append(job)
        return job

    def running(self):
        return [j.name for j in self.jobs if j.finished is None]
