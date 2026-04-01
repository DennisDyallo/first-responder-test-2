# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Return Value on Empty List

Should `calculate_average()` return `None`, `0`, `float('nan')`, or raise a custom exception when given an empty list?

- [ ] Return None
- [ ] Return 0
- [ ] Return float('nan')
- [ ] Raise custom ValueError with message
- [x] No preference

> Notes: Match what the existing tests assert — read the test file first.

---

### Q2: Caller Behavior

How do callers currently handle the return value — do any of them assume a numeric result and would break if `None` is returned?

> Answer: Only fix to make the existing tests pass. Don't worry about other callers.

---

### Q3: Test Coverage Scope

Should new tests cover only the empty list case, or also edge cases like a single-element list, all-zeros input, and very large lists?

- [x] Empty list only
- [ ] Empty list + single element
- [ ] Full edge case suite
- [ ] No preference

> Notes: Just make the existing tests pass.

---

### Q4: Language / File Location

What file and function signature should be fixed — is this Python, and is `calculate_average` in a specific module (e.g. `utils.py`, `stats.py`)?

> Answer: Python, in `stats.py` or `average.py` — check the actual repo files.

---

### Q5: Deploykit Impact

Does this fix require any network calls, external dependencies, or file I/O that would affect `egressFQDNs`, secrets, or infrastructure settings in `deploykit.yaml`?

- [x] No external dependencies (no deploykit changes needed)
- [ ] Yes — external calls needed
- [ ] No preference

> Notes: Pure logic fix, no infrastructure changes.

---

- [x] All questions answered (check when complete)
