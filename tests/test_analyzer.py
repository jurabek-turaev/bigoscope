import ast
import textwrap

import pytest

from bigoscope.static.analyzer import analyze


def complexity_of(code: str) -> str:
    tree = ast.parse(textwrap.dedent(code))
    return str(analyze(tree))


CASES = [
    pytest.param("x = 1", "O(1)", id="assignment"),
    pytest.param(
        """
        for i in range(n):
            x = i
        """,
        "O(n)",
        id="single-loop",
    ),
    pytest.param(
        """
        for i in range(n):
            for j in range(n):
                x = 1
        """,
        "O(n^2)",
        id="nested-loops",
    ),
    pytest.param(
        """
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    x = 1
        """,
        "O(n^3)",
        id="triple-nested",
    ),
    pytest.param(
        """
        for i in range(n):
            x = 1
        for j in range(n):
            x = 1
        """,
        "O(n)",
        id="sequential-loops",
    ),
    pytest.param(
        """
        for i in range(5):
            for j in range(n):
                x = 1
        """,
        "O(n)",
        id="constant-outer-loop",
    ),
    pytest.param(
        """
        while n > 1:
            n //= 2
            steps += 1
        """,
        "O(log n)",
        id="while-halving",
    ),
    pytest.param(
        """
        while i < n:
            i += 1
        """,
        "O(n)",
        id="while-linear",
    ),
    pytest.param(
        """
        while i < n:
            i *= 2
        """,
        "O(log n)",
        id="while-doubling",
    ),
    pytest.param(
        """
        while n > 1:
            n = n // 2
        """,
        "O(log n)",
        id="while-halving-assign",
    ),
    pytest.param(
        """
        while n > 1:
            n = m // 2
        """,
        "O(n)",
        id="while-assign-other-var",
    ),
    pytest.param(
        """
        for x in items:
            while n > 1:
                n //= 2
        """,
        "O(n log n)",
        id="for-with-halving-while",
    ),
    pytest.param("sorted(xs)", "O(n log n)", id="sorted-call"),
    pytest.param("xs.sort()", "O(n log n)", id="sorted-method"),
    pytest.param("xs.append(1)", "O(1)", id="append-is-constant"),
    pytest.param("print(xs)", "O(1)", id="unknown-call"),
    pytest.param("sum(sorted(xs))", "O(n log n)", id="nested-calls-add"),
    pytest.param("x in xs", "O(n)", id="in-list"),
    pytest.param("x not in xs", "O(n)", id="not-in-list"),
    pytest.param("i < n", "O(1)", id="plain-compare"),
    pytest.param(
        """
        for y in ys:
            xs.index(y)
        """,
        "O(n^2)",
        id="method-in-loop",
    ),
    pytest.param(
        """
        for y in sorted(xs):
            print(y)
        """,
        "O(n log n)",
        id="expensive-iter-runs-once",
    ),
]


@pytest.mark.parametrize(("code", "expected"), CASES)
def test_analyze(code: str, expected: str) -> None:
    assert complexity_of(code) == expected
