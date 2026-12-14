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
        done = [j for j in self.jobs if j.finished is not None]
        if not done:
            return 0
        return sum(j.finished - j.started for j in done) / len(done)

    def slowest(self):
        done = [j for j in self.jobs if j.finished is not None]
        return max(done, key=lambda j: j.finished - j.started).name

    def finished_on(self, day):
        return [j.name for j in self.jobs if self._end(j) // DAY == day]
