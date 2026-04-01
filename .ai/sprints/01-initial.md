# Sprint 1: Fix ZeroDivisionError in calculate_average

## Sprint Goal

Guard `calculate_average()` against empty list input by returning `0.0`, and verify the fix with a pytest test.

## Tasks

- [x] Fix the empty-list crash and add test coverage
  - [x] coder: In `average.py`, add an early-return guard (`if not numbers: return 0.0`) before the division; in `test_average.py`, add `test_average_empty` asserting `calculate_average([]) == 0.0`; run `pytest` to confirm all tests pass
  - [x] _reviewer: Confirm `calculate_average([])` returns `0.0`, existing non-empty cases are unaffected, `pytest` exits 0, and no new dependencies or infrastructure changes were introduced

## Definition of Done

- `calculate_average([])` returns `0.0` instead of raising `ZeroDivisionError`
- A `test_average_empty` test exists in `test_average.py` and passes
- All pre-existing tests continue to pass
- No changes to `deploykit.yaml`, `.github/workflows/deploy.yaml`, or any file outside `average.py` and `test_average.py`
- `pytest` exits with code 0
