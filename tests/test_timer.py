from bigoscope.dynamic.timer import time_call


def test_time_call_does_not_mutate_argument():
    data = [3, 1, 2]
    time_call(lambda items: items.sort(), data)
    assert data == [3, 1, 2]


def test_time_call_runs_func_repeats_times():
    calls = []
    time_call(lambda item: calls.append(item), "x", repeats=3)
    assert calls == ["x", "x", "x"]
