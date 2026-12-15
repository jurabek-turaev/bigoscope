import pytest
from bigoscope.complexity import Complexity
from bigoscope.dynamic.fit import CANDIDATES, best_fit

SIZES = [1000, 2000, 4000, 8000]


@pytest.mark.parametrize("complexity", CANDIDATES, ids=str)
def test_best_fit_finds_ideal_curve(complexity: Complexity) -> None:
    times = [0.001 * complexity.evaluate(n) for n in SIZES]
    assert best_fit(SIZES, times) == complexity


def test_best_fit_real_pairs_measurement() -> None:
    sizes = [500, 1000, 2000, 4000]
    times = [0.0029, 0.0121, 0.0461, 0.1866]
    assert best_fit(sizes, times) == Complexity(2, 0)


def test_best_fit_needs_two_sizes() -> None:
    with pytest.raises(ValueError):
        best_fit([8000], [0.76])
