# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Return Value on Empty List

Should `calculate_average()` return a specific sentinel value when given an empty list, or raise a custom exception?

- [x] Return `None`
- [ ] Return `0`
- [ ] Return `float('nan')`
- [ ] Raise custom `EmptyListError`
- [ ] Raise `ValueError` with message
- [ ] No preference

> Notes: Match what the existing tests expect.

---

### Q2: Existing Test Expectations

Do the failing tests already assert a specific behavior for empty input (e.g., expect `None` or a specific exception), or do they just assert "no crash"?

> Answer: Check what the existing tests in `test_stats.py` assert for the empty list case and match that behavior exactly.

---

### Q3: Function Location

Where is `calculate_average()` defined — is it a standalone utility, part of a class, or inside a specific module? (Knowing the file path helps avoid touching unrelated code.)

> Answer: It's in `stats.py` as a standalone function.

---

### Q4: Scope of Fix

Should the fix be limited strictly to the empty-list guard, or are there other edge cases to handle (e.g., non-numeric values, `None` items in the list)?

- [x] Empty list only
- [ ] Empty list + None items
- [ ] Empty list + type validation
- [ ] All edge cases
- [ ] No preference

> Notes: Fix only the empty list guard to make the existing tests pass.

---

- [x] All questions answered (check when complete)
