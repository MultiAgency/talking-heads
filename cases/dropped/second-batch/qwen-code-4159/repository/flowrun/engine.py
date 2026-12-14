from flowrun.models import Run


class Refused(Exception):
    pass


class Engine:
    def __init__(self):
        self.runs = {}

    def start_run(self, session_id=""):
        run = Run(len(self.runs) + 1, session_id)
        self.runs[run.id] = run
        return run

    def finish_run(self, run_id):
        run = self._run(run_id)
        run.status = "finished"
        return run

    def list_runs(self):
        return list(self.runs.values())

    def _run(self, run_id):
        if run_id not in self.runs:
            raise Refused("no such run")
        return self.runs[run_id]
