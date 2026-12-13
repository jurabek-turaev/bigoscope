import time
from collections.abc import Callable
from typing import Any


def time_call(func: Callable[[Any], Any], arg: Any, repeats: int = 5) -> float:
    best = float("inf")
    for _ in range(repeats):
        start = time.perf_counter()
        func(arg)
        elapsed = time.perf_counter() - start
        best = min(best, elapsed)
    return best

