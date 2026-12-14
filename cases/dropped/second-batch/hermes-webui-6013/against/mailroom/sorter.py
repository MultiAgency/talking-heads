from functools import lru_cache

from mailroom import config


_description = []


@lru_cache(maxsize=None)
def folder_for(subject, sender):
    text = (subject + " " + sender).lower()
    for pattern, folder in config.RULES:
        if pattern in text:
            return folder
    return config.DEFAULT_FOLDER


def describe_rules():
    global _description
    if not _description:
        _description = ["{} -> {}".format(pattern, folder) for pattern, folder in config.RULES]
    return list(_description)


class Sorter:
    @property
    def rules(self):
        return [(pattern, folder) for pattern, folder in config.RULES]

    @property
    def default_folder(self):
        return config.DEFAULT_FOLDER

    def folder_for(self, subject, sender):
        return folder_for(subject, sender)


def sort(messages):
    return [(m["subject"], folder_for(m["subject"], m["sender"])) for m in messages]


def counts(messages):
    tally = {}
    for _, folder in sort(messages):
        tally[folder] = tally.get(folder, 0) + 1
    return tally
