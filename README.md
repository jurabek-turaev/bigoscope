# bigoscope

Estimate the Big O complexity of Python code — and learn why.

> **Early version (0.2).** It understands `for` and simple `while` loops,
> and knows the cost of common built-ins like `sorted()`.
> See [Limitations](#limitations).

## Install

```bash
pip install bigoscope
```

## Usage

```bash
bigoscope analyze my_code.py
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
$ bigoscope analyze my_code.py
def find_pairs  ->  O(n^2)
```

## How it works

bigoscope reads your code **without running it** (using Python's `ast`
module) and applies two rules:

- **Sequential code — keep the largest:** `O(n) + O(n^2) = O(n^2)`
- **Nested code — multiply:** `O(n) * O(n) = O(n^2)`

It also knows that:

- A `while` loop that halves or doubles its variable (`n //= 2`, `i *= 2`)
  runs `O(log n)` times; one that steps by a constant (`i += 1`) runs `O(n)` times.
- Some built-ins are not free: `sorted()` and `.sort()` are `O(n log n)`;
  `sum()`, `min()`, `max()`, `.index()` and `x in xs` are `O(n)`.

## Limitations

Version 0.2 is still small:

- `while` loops are understood only when the loop variable is updated with
  `+=`, `-=`, `*=`, `/=`, `//=`, `<<=` or `>>=`. Anything else is assumed `O(n)`.
- The type of a variable is unknown, so `x in xs` is assumed to scan a list
  (`O(n)`), even when `xs` is a set or dict (`O(1)`).
- Methods are recognised by name only: `.count()` is treated as `O(n)`
  on any object.
- Slices like `xs[i:]` are counted as `O(1)`, although they copy.
- Unknown function calls count as `O(1)`.
- Methods inside classes and `async def` functions are skipped.
- Everything is measured in a single size `n`.

## License

MIT
