# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Return Value for Empty Input

Should `calculate_average()` return `0.0` for empty input, or would `None` (indicating "no data") be more semantically correct for downstream consumers?

- [x] Return 0.0
- [ ] Return None
- [ ] Raise a custom exception
- [ ] No preference

> Notes:

---

### Q2: Input Validation Scope

Should the guard also handle other edge cases like `None` input, non-numeric elements, or single-element lists, or strictly only empty lists?

- [x] Empty list only
- [ ] Empty list and None input
- [ ] Full input validation
- [ ] No preference

> Notes: Keep it simple.

---

### Q3: Type Hint and Signature

Should the function signature be updated with type hints (e.g., `def calculate_average(numbers: list[float]) -> float`) as part of this fix?

- [ ] Yes add type hints
- [x] No keep as-is
- [ ] No preference

> Notes:

---

### Q4: Test Coverage Expectations

Beyond the existing `test_average.py`, should additional test cases be added (e.g., single-element list, negative numbers, very large lists), or just verify the empty-list case passes?

- [x] Only verify existing tests pass
- [ ] Add empty-list test case
- [ ] Comprehensive edge-case coverage
- [ ] No preference

> Notes:

---

### Q5: Behavior Documentation

Should the function's docstring be added or updated to document the empty-list behavior, or is the code change sufficient?

- [ ] Add/update docstring
- [x] Code change only
- [ ] No preference

> Notes:

---

- [x] All questions answered (check when complete)
