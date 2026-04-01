# Sprint 1: Fix calculate_average Empty List Crash

## Sprint Goal

Fix `calculate_average()` to return `0.0` on empty list so all tests pass.

## Tasks

- [x] Fix the empty-list bug and verify tests pass
  - [x] coder: Add empty-list guard to `calculate_average()` in `average.py` returning `0.0`, and confirm all three test cases in `test_average.py` pass
  - [x] _reviewer: Run `pytest test_average.py` and validate all tests pass with no errors or warnings

## Definition of Done

- `calculate_average([])` returns `0.0` without raising an exception
- All three tests in `test_average.py` pass (`test_average_basic`, `test_average_single`, `test_average_empty`)
- No changes made to `deploykit.yaml` or `.github/workflows/deploy.yaml`
