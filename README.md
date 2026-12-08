# bigometer

Estimate the Big O complexity of Python code — and learn why.

> **Early version (0.1).** It understands `for` loops only.
> See [Limitations](#limitations).

## Install

```bash
pip install big-o-meter
```

## Usage

```bash
bigometer analyze my_code.py
```

Example:

```python
# my_code.py
def find_pairs(nums):
    result = []
    for i in range(len(nums)):
        for j in range(len(nums)):
            if nums[i] + nums[j] == 0:
                result.append((i, j))
    return result
```

```
$ bigometer analyze my_code.py
def find_pairs  ->  O(n^2)
```

## How it works

bigometer reads your code **without running it** (using Python's `ast`
module) and applies two rules:

- **Sequential code — keep the largest:** `O(n) + O(n^2) = O(n^2)`
- **Nested code — multiply:** `O(n) * O(n) = O(n^2)`

## Limitations

Version 0.1 is intentionally small:

- Only `for` loops are understood (`while` loops are not yet).
- Every function call counts as `O(1)` — even `sorted()`.
- Methods inside classes are skipped.
- Every loop is assumed to run `n` times, unless it is `range(<number>)`.

## License

MIT
