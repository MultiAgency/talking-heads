from digest.mdsafe import code_span
from digest.models import Task


class Digest:
    def __init__(self):
        self.tasks = []

    def add_task(self, title, tags=()):
        if not title.strip():
            raise ValueError("a task needs a title")
        task = Task(len(self.tasks) + 1, title.strip(), False, set(tags))
        self.tasks.append(task)
        return task

    def complete_task(self, task_id):
        self._task(task_id).done = True

    def render(self):
        lines = ["# Standup digest", ""]
        done = sum(1 for task in self.tasks if task.done)
        lines.append("_%d tasks, %d done_" % (len(self.tasks), done))
        lines.append("")
        for tag in sorted({tag for task in self.tasks for tag in task.tags}):
            lines.append("### " + code_span(tag))
            lines.extend(self._task_lines(t for t in self.tasks if tag in t.tags))
            lines.append("")
        untagged = [task for task in self.tasks if not task.tags]
        if untagged:
            lines.extend(self._task_lines(untagged))
            lines.append("")
        lines.append("_built by the standup digest_")
        return "\n".join(lines) + "\n"

    def _task_lines(self, tasks):
        return [
            "- [%s] %s" % ("x" if task.done else " ", code_span(task.title))
            for task in tasks
        ]

    def _task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task
        raise KeyError(task_id)
