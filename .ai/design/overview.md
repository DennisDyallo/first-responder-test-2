# Design Overview: calculate_average Empty List Fix

## 1. Overview

`calculate_average()` in `average.py` crashes with `ZeroDivisionError` when called with an empty list because it unconditionally divides by `len(numbers)`. The fix makes the function return `0.0` for an empty list, matching what the existing test (`test_average_empty`) asserts.

## 2. Architecture

Single-module Python utility. No services, no infrastructure dependencies.

```
average.py          — calculate_average() function
test_average.py     — pytest tests (basic, single element, empty list)
```

## 3. Key Components

| File | Responsibility |
|------|---------------|
| `average.py` | Computes the arithmetic mean of a list of numbers |
| `test_average.py` | Validates correct output for basic, single-element, and empty-list inputs |

## 4. Data Flow

```
caller → calculate_average(numbers)
              ↓
         len(numbers) == 0?
           yes → return 0.0
           no  → return sum(numbers) / len(numbers)
```

## 5. Technology Choices

| Choice | Rationale |
|--------|-----------|
| Python | Existing codebase language |
| pytest | Existing test framework (inferred from test file conventions) |
| No external libraries | Pure stdlib — `sum()` and `len()` are sufficient |

## 6. Change Required

Guard against empty input in `average.py`:

```python
def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)
```

No deploykit changes needed — this is a pure logic fix with no external dependencies.
