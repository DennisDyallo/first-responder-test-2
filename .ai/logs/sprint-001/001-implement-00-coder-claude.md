# Agent Invocation Log

## Metadata

| Field | Value |
|-------|-------|
| Timestamp | 2026-04-02T00:37:24+02:00 |
| Sprint | 1 |
| Phase | implement |
| Task | 0 - Add empty-list guard (`if len(numbers) == 0: return 0.0`) at the top of `calculate_average` in `average.py` so all three tests in `test_average.py` pass |
| Agent | claude |
| Skill | coder |
| Duration | 21.60s |
| Status | success |

## Prompt

```
You are working on a software project.

## Design Context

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


## Skill Guidelines


# Coder

Write clean, maintainable code and tests together.

## Principles
- Keep functions small and focused
- Use meaningful names
- Handle errors appropriately
- Follow language conventions

## Testing
- Write tests alongside your implementation — do NOT leave testing for a separate step
- Test happy path, error conditions, and edge cases
- Keep dependencies minimal

**IMPORTANT**: This skill is for implementation only. Do NOT modify sprint
checkboxes or mark tasks as complete. Only the reviewer skill can do that.


## Current Task

**Main Task**: Fix calculate_average and verify tests pass

**Sub-task**: Add empty-list guard (`if len(numbers) == 0: return 0.0`) at the top of `calculate_average` in `average.py` so all three tests in `test_average.py` pass

## Instructions

Complete the sub-task above. Output any files that should be created or modified.
For each file, use this format:

### File: path/to/file.ext
```
file contents here
```

If no files need to be created, just describe what you did.
```

## Response

```
### File: average.py
```python
def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    if len(numbers) == 0:
        return 0.0
    return sum(numbers) / len(numbers)

if __name__ == "__main__":
    print(calculate_average([1, 2, 3, 4, 5]))
```

Added the empty-list guard. `ZeroDivisionError` is prevented by returning `0.0` before the division when the list is empty.
```

