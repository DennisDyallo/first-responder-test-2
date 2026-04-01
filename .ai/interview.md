# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Return Value Type Strictness

The goal specifies returning `0.0` (float). Should the function enforce a float return type consistently across all inputs, or only for the empty list edge case? ---

- [ ] Float always (coerce int inputs to float)
- [ ] Float only for empty list
- [x] Leave non-empty return type unchanged
- [ ] No preference

> Notes:

---

### Q2: Test Framework

Which test framework is already in use for this project? ---

- [x] pytest
- [ ] unittest
- [ ] doctest
- [ ] No preference

> Notes:

---

### Q3: None vs Empty List

Should `None` passed as input be treated the same as `[]` and return `0.0`, or raise a TypeError as before? --- These are the only genuinely ambiguous points. Everything else — the fix itself, scope (empty list only), return value (0.0), no infrastructure changes needed — is already decided by the goal statement.

- [ ] Treat None same as empty list (return 0.0)
- [x] Keep existing behavior (raise TypeError)
- [ ] No preference

> Notes:

---

- [x] All questions answered (check when complete)
