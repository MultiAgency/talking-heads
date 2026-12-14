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

    def _end(self, job):
        return job.finished if job.finished is not None else job.updated

    def average_duration(self):
        if not self.jobs:
            return 0
        return sum(self._end(j) - j.started for j in self.jobs) / len(self.jobs)

    def slowest(self):
        return max(self.jobs, key=lambda j: self._end(j) - j.started).name

    def finished_on(self, day):
        return [j.name for j in self.jobs if j.finished is not None and j.finished // DAY == day]
