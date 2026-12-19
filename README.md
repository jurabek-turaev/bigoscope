# bigoscope

Estimate the Big O complexity of Python code — and learn why.

> **Early version (0.3).** It reads `for` and simple `while` loops,
> knows the cost of common built-ins like `sorted()`, and can also
> **measure** a function by running it.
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

## Measure

`analyze` only reads the code. `measure` **runs** one function on growing lists and times it, then compares both answers:

```
$ bigoscope measure my_code.py find_pairs
def find_pairs
  static:    O(n^2)
  measured:  O(n^2)
```

The function must take exactly one argument: a list of integers.
If the two estimates differ, bigoscope prints a note - one of them is
probably wrong, and that is worth a closer look.

> **Warning:** `measure` imports and runs the file, just like `python my_code.py`.
> Only measure code you trust.

## How it works

bigoscope reads your code **without running it** (using Python's `ast`
module) and applies two rules:

- **Sequential code — keep the largest:** `O(n) + O(n^2) = O(n^2)`
- **Nested code — multiply:** `O(n) * O(n) = O(n^2)`

It also knows that:

- A `while` loop that halves or doubles its variable (`n //= 2`, `n = n // 2`,
  `i *= 2`) runs `O(log n)` times; one that steps by a constant (`i += 1`)
  runs `O(n)` times.
- Some built-ins are not free: `sorted()` and `.sort()` are `O(n log n)`;
  `sum()`, `min()`, `max()`, `.index()` and `x in xs` are `O(n)`.

## Limitations

Version 0.3 is still small:

- `while` loops are understood only when the loop variable is updated with
  `+=`, `-=`, `*=`, `/=`, `//=`, `<<=`, `>>=` or the same written out
  (`i = i // 2`). Anything else is assumed `O(n)`.
- The type of a variable is unknown, so `x in xs` is assumed to scan a list
  (`O(n)`), even when `xs` is a set or dict (`O(1)`).
- Methods are recognised by name only: `.count()` is treated as `O(n)`
  on any object.
- Slices like `xs[i:]` are counted as `O(1)`, although they copy.
- Unknown function calls count as `O(1)`.
- Methods inside classes and `async def` functions are skipped.
- Everything is expressed in a single size `n`.
- `measure` only feeds shuffled lists of integers; functions that need other
  input (strings, two arguments, a sorted list) can't be measured yet.
- Measured results are estimates: timing noise can blur close classes such as
  `O(1)` vs `O(log n)` or `O(n)` vs `O(n log n)`.

## License

MIT
