from bigoscope.complexity import N, N_LOG_N, O1, Complexity


# Plain function calls: sorted(x), sum(x), ...
FUNCTION_COSTS: dict[str, Complexity] = {
    "sorted": N_LOG_N,
    "sum": N,
    "min": N,
    "max": N,
    "any": N,
    "all": N,
    "list": N,
    "set": N,
    "len": O1,
}


# Method calls: x.sorted(), x.index(x), ...
METHOD_COSTS: dict[str, Complexity] = {
    "sort": N_LOG_N,
    "index": N,
    "count": N,
    "copy": N,
    "remove": N,
    "insert": N,
    "append": O1,
}
