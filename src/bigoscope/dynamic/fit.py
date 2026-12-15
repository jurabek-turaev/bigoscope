from bigoscope.complexity import LOG, N, N_LOG_N, O1, Complexity

CANDIDATES = [O1, LOG, N, N_LOG_N, Complexity(2, 0), Complexity(3, 0)]


def spread(complexity: Complexity, sizes: list[int], times: list[float]) -> float:
    ratios = [t / complexity.evaluate(n) for n, t in zip(sizes, times)]
    return max(ratios) / min(ratios)


def best_fit(sizes: list[int], times: list[float]) -> Complexity:
    if len(sizes) < 2:
        raise ValueError("need at least two sizes to see growth")
    return min(CANDIDATES, key=lambda c: spread(c, sizes, times))
