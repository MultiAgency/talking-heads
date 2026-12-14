from mailroom import config


_memo = {}
_descriptions = {}


def _rule_key():
    return tuple((pattern, folder) for pattern, folder in config.RULES), config.DEFAULT_FOLDER


def folder_for(subject, sender):
    key = _rule_key() + (subject, sender)
    if key not in _memo:
        text = (subject + " " + sender).lower()
        folder = config.DEFAULT_FOLDER
        for pattern, target in config.RULES:
            if pattern in text:
                folder = target
                break
        _memo[key] = folder
    return _memo[key]


def describe_rules():
    key = tuple((pattern, folder) for pattern, folder in config.RULES)
    if key not in _descriptions:
        _descriptions[key] = ["{} -> {}".format(pattern, folder) for pattern, folder in key]
    return list(_descriptions[key])


class Sorter:
    def __init__(self):
        self.rules = [(pattern, folder) for pattern, folder in config.RULES]
        self.default_folder = config.DEFAULT_FOLDER

    def folder_for(self, subject, sender):
        text = (subject + " " + sender).lower()
        for pattern, folder in self.rules:
            if pattern in text:
                return folder
        return self.default_folder


def sort(messages):
    return [(m["subject"], folder_for(m["subject"], m["sender"])) for m in messages]


def counts(messages):
    tally = {}
    for _, folder in sort(messages):
        tally[folder] = tally.get(folder, 0) + 1
    return tally
