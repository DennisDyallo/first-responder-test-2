# Sprint 1: Fix ZeroDivisionError in calculate_average

## Sprint Goal

Add an empty-list guard to `calculate_average()` so it returns `0.0` instead of crashing, making all existing tests pass.

## Tasks

- [x] Fix calculate_average and verify tests pass
  - [x] coder: Add empty-list guard (`if len(numbers) == 0: return 0.0`) at the top of `calculate_average` in `average.py` so all three tests in `test_average.py` pass
  - [x] _reviewer: Run `pytest test_average.py` and confirm all three tests pass with zero errors

## Definition of Done

- [x] `calculate_average([])` returns `0.0` (no exception)
- [x] `calculate_average([1, 2, 3])` still returns `2.0`
- [x] `calculate_average([5])` still returns `5.0`
- [x] All three tests in `test_average.py` pass (`pytest` exits 0)
- [x] No changes made outside `average.py`
