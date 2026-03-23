# Sprint 01: Empty List Guard

## Sprint Goal

Add a guard clause to `calculate_average()` that returns `0.0` for empty input, fixing the `ZeroDivisionError`, and verify all tests pass.

## Tasks

- [x] Fix calculate_average and verify tests
  - [x] python-coder: Add empty-list guard clause (`if not numbers: return 0.0`) to `calculate_average()` in `average.py`, then run `test_average.py` to confirm all tests pass
  - [x] _reviewer: Verify the guard clause handles empty list correctly, existing behavior is preserved, and all tests pass with zero failures

## Definition of Done

- [x] `calculate_average([])` returns `0.0` without raising an exception
- [x] `calculate_average([1, 2, 3])` still returns `2.0` (existing behavior unchanged)
- [x] All tests in `test_average.py` pass
- [x] No other files modified beyond `average.py`
