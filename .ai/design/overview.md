# Design Overview

## 1. Overview

A Python utility module providing a `calculate_average()` function that computes the arithmetic mean of a list of numbers. The current implementation crashes with a `ZeroDivisionError` when called with an empty list, causing test failures. The fix is to add an empty-list guard that returns `0.0`, matching the expected behavior defined in the test suite.

## 2. Architecture

The project is a single-module Python application with a minimal structure:

```
repo/
  average.py          # Core logic — calculate_average() function
  test_average.py     # Pytest test suite (3 test cases)
  deploykit.yaml      # Yubico infra-deploykit deployment descriptor
  GOAL.md             # Task description
```

There is no web server, API layer, or external dependencies. The deployment descriptor (`deploykit.yaml`) defines a single component with a health check endpoint on port 8080, but the current scope of work is limited to fixing the pure function — no infrastructure changes are required.

## 3. Key Components

### `average.py` — Core Module

| Element | Responsibility |
|---------|---------------|
| `calculate_average(numbers)` | Accepts a list of numbers, returns the arithmetic mean as a float. Must handle edge case of an empty list by returning `0.0`. |
| `__main__` block | Demo entry point for manual testing. Not part of the fix scope. |

### `test_average.py` — Test Suite

| Test | Input | Expected Output |
|------|-------|-----------------|
| `test_average_basic` | `[1, 2, 3]` | `2.0` |
| `test_average_single` | `[5]` | `5.0` |
| `test_average_empty` | `[]` | `0.0` |

The third test (`test_average_empty`) is the failing case. It defines the contract: an empty list must return `0.0`, not raise an exception.

### `deploykit.yaml` — Deployment Descriptor

Defines a single component (`app`) targeting Yubico's infra-deploykit platform. No changes are needed for this fix — no new egress, secrets, database, or bucket requirements are introduced.

## 4. Data Flow

```
Input (list of numbers)
  │
  ▼
calculate_average()
  │
  ├── len(numbers) == 0 → return 0.0   [NEW: empty-list guard]
  │
  └── len(numbers) > 0  → return sum(numbers) / len(numbers)
  │
  ▼
Output (float)
```

The data flow is trivial: a list goes in, a float comes out. The fix introduces a single branch at the top of the function to short-circuit the division when the list is empty.

## 5. Technology Choices

| Choice | Rationale |
|--------|-----------|
| **Python** | Existing codebase language. No reason to change for a one-line bug fix. |
| **pytest** | Implied by test file structure (`test_` prefix, bare `assert` statements). Standard Python test runner, zero configuration needed. |
| **No external libraries** | `sum()` and `len()` are builtins. No dependencies required. |
| **No deploykit changes** | The fix is a pure function correction with no new I/O, network calls, or infrastructure needs. `deploykit.yaml` remains unchanged. |

## Implementation Plan

The fix is a single conditional check added to `calculate_average()`:

```python
def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)
```

**Verification**: Run `pytest test_average.py` — all three tests must pass, including `test_average_empty`.

**Deployment impact**: None. No `deploykit.yaml` modifications required.
