# Design Overview: calculate_average Fix

## 1. Overview

`calculate_average()` in `average.py` crashes with `ZeroDivisionError` when called with an empty list because it unconditionally divides `sum(numbers)` by `len(numbers)`, and `len([])` is `0`. The fix is a single guard: return `0.0` when the input list is empty, matching what `test_average.py` asserts.

## 2. Architecture

Single-module Python utility. No services, no infrastructure, no dependencies beyond the standard library.

```
average.py          # standalone function: calculate_average()
test_average.py     # pytest test suite
```

## 3. Key Components

| File | Responsibility |
|------|---------------|
| `average.py` | Defines `calculate_average(numbers)` — sums a list and divides by count |
| `test_average.py` | Three test cases: basic list, single element, empty list |

## 4. Data Flow

```
caller → calculate_average(numbers)
           │
           ├─ len(numbers) == 0 → return 0.0
           │
           └─ len(numbers) > 0 → return sum(numbers) / len(numbers)
```

## 5. Technology Choices

| Choice | Rationale |
|--------|-----------|
| Python | Existing codebase language |
| pytest | Existing test runner (imports from `average`, uses `assert`) |
| No external libraries | stdlib `sum()` and `len()` are sufficient |

## Fix

Add an empty-list guard at the top of `calculate_average`:

```python
def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    if len(numbers) == 0:
        return 0.0
    return sum(numbers) / len(numbers)
```

This makes all three tests pass without changing the function's behaviour for non-empty inputs.
