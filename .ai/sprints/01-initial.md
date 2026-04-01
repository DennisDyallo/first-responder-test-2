# Sprint 1: Fix calculate_average ZeroDivisionError on Empty List

## Sprint Goal

Guard `calculate_average()` against empty input so all three existing tests pass without error.

## Tasks

- [x] Fix calculate_average and verify tests pass
  - [x] coder: Add empty-list guard to `calculate_average()` in `average.py` — return `0.0` when `numbers` is empty — and confirm all three pytest tests (`test_average_basic`, `test_average_single`, `test_average_empty`) pass
  - [x] _reviewer: Run `pytest` and confirm zero failures, zero errors, and no regressions on basic and single-element cases

## Definition of Done

- `calculate_average([])` returns `0.0` instead of raising `ZeroDivisionError`
- All three tests in `test_average.py` pass (`test_average_basic`, `test_average_single`, `test_average_empty`)
- No new files created; only `average.py` is modified
- No deploykit changes required (pure logic fix, no external dependencies)
