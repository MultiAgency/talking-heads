import random
import string


def reverse(value):
    return value[::-1]


def sort_words(text):
    return " ".join(sorted(text.split()))


def check_reverse_roundtrip(samples=100):
    if samples <= 0:
        raise ValueError("samples must be positive")
    rng = random.Random(0)
    for _ in range(samples):
        size = rng.randint(0, 8)
        text = "".join(rng.choice(string.ascii_letters) for _ in range(size))
        if reverse(reverse(text)) != text:
            raise AssertionError("reverse is not an involution")
    return samples


def check_sort_words_preserves(samples=100):
    if samples <= 0:
        raise ValueError("samples must be positive")
    rng = random.Random(1)
    words = ["alpha", "beta", "gamma", "delta"]
    for _ in range(samples):
        text = " ".join(rng.choice(words) for _ in range(rng.randint(0, 5)))
        if sorted(sort_words(text).split()) != sorted(text.split()):
            raise AssertionError("sorting changed the words")
    return samples


def check_examples(cases, samples=100):
    for _ in range(samples):
        for before, after in cases:
            if reverse(before) != after:
                raise AssertionError("example failed")
    return len(cases)
