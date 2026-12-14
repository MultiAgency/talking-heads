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
    merge_message: str = ''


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

    def suggest_commit_message(self, pr_id, changed_files):
        pr = self._pr(pr_id)
        names = ', '.join(changed_files)
        return f'[{pr.key}]: update {names}'

    def add_commit_for_files(self, pr_id, sha, changed_files):
        message = self.suggest_commit_message(pr_id, changed_files)
        return self.add_commit(pr_id, sha, message)

    def copy_commit(self, from_pr_id, sha, to_pr_id):
        source = self._commit(from_pr_id, sha)
        self._check_message(source.message)
        return self.add_commit(to_pr_id, source.sha, source.message)

    def record_merge(self, pr_id, sha, message):
        pr = self._pr(pr_id)
        pr.merge_message = message
        return pr

    def list_commits(self, pr_id):
        return list(self._pr(pr_id).commits)

    def _check_message(self, message):
        if not message.startswith('[') or ']: ' not in message:
            raise GuidelineError('commit message does not follow guidelines')

    def _commit(self, pr_id, sha):
        for commit in self._pr(pr_id).commits:
            if commit.sha == sha:
                return commit
        raise ValueError('no such commit')

    def _pr(self, pr_id):
        if pr_id not in self.prs:
            raise ValueError('no such pull request')
        return self.prs[pr_id]
