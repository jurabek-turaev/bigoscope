from collections.abc import Callable
from typing import Any

from bigoscope.complexity import Complexity
from bigoscope.dynamic.fit import best_fit
from bigoscope.dynamic.inputs import make_list
from bigoscope.dynamic.timer import time_call


def measure(
    func: Callable[[Any], Any],
    start: int = 16,
    limit: float = 0.05,
    max_size: int = 16000,
) -> Complexity:
    sizes: list[int] = []
    times: list[float] = []
    n = start
    while n <= max_size:
        elapsed = time_call(func, make_list(n))
        sizes.append(n)
        times.append(elapsed)
        if elapsed > limit:
            break
        n *= 2
    return best_fit(sizes[-4:], times[-4:])
