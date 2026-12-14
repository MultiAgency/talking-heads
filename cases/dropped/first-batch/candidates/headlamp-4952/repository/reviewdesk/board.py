from dataclasses import dataclass, field


class GuidelineError(Exception):
    pass


@dataclass
class Commit:
    sha: str
    message: str


@dataclass
class PullRequest:
    id: int
    title: str
    key: str
    commits: list = field(default_factory=list)


class Board:
    def __init__(self):
        self.prs = {}

    def open_pull_request(self, title, key):
        if not title.strip():
            raise ValueError('a pull request needs a title')
        pr = PullRequest(len(self.prs) + 1, title.strip(), key.strip())
        self.prs[pr.id] = pr
        return pr

    def add_commit(self, pr_id, sha, message):
        pr = self._pr(pr_id)
        commit = Commit(sha, message)
        pr.commits.append(commit)
        return commit

    def list_commits(self, pr_id):
        return list(self._pr(pr_id).commits)

    def _pr(self, pr_id):
        if pr_id not in self.prs:
            raise ValueError('no such pull request')
        return self.prs[pr_id]
