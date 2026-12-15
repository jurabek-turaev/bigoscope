import random


def make_list(n: int, seed: int = 0) -> list[int]:
    items = list(range(n))
    random.Random(seed).shuffle(items)
    return items