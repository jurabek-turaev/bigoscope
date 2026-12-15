from collections.abc import Callable
from typing import Any

from bigoscope.complexity import Complexity
from bigoscope.dynamic.fit import best_fit
from bigoscope.dynamic.inputs import make_list
from bigoscope.dynamic.timer import time_call

SIZES = [1000, 2000, 4000, 8000]


def measure(func: Callable[[Any], Any], sizes: list[int]) -> Complexity:
    times = [time_call(func, make_list(n)) for n in sizes]
    return best_fit(sizes, times)
