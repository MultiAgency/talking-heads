from mailroom import config


def folder_for(subject, sender):
    text = (subject + " " + sender).lower()
    for pattern, folder in config.RULES:
        if pattern in text:
            return folder
    return config.DEFAULT_FOLDER


def sort(messages):
    return [(m["subject"], folder_for(m["subject"], m["sender"])) for m in messages]


def counts(messages):
    tally = {}
    for _, folder in sort(messages):
        tally[folder] = tally.get(folder, 0) + 1
    return tally
