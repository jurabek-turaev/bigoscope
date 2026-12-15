import pytest
from bigoscope.complexity import Complexity


ONE = Complexity()
LOG = Complexity(0, 1)
N = Complexity(1, 0)


def test_str() -> None:
    assert str(ONE) == "O(1)"
    assert str(N * LOG) == "O(n log n)"
    assert str(N * N) == "O(n^2)"


def test_nested_code_multiplies() -> None:
    assert N * N == Complexity(2, 0)
    assert ONE * N == N


def test_sequential_code_keeps_the_largest() -> None:
    assert N + N == N
    assert N + N * N == N * N
    assert N > Complexity(0, 3)


@pytest.mark.parametrize(
    ("complexity", "expected"),
    [
        (ONE, 1),
        (LOG, 10),
        (N, 1024),
        (Complexity(1, 1), 10240),
        (Complexity(2, 0), 1024 * 1024),
    ],
)
def test_evaluate(complexity: Complexity, expected: float) -> None:
    assert complexity.evaluate(1024) == expected
