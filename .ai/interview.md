# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Empty List Return Value

The test expects `calculate_average([])` to return `0.0`. Is returning zero the correct business behavior, or should an empty list raise a `ValueError` (since the average of no numbers is mathematically undefined)?

- [x] Return 0.0 (as test expects)
- [ ] Return None
- [ ] Raise ValueError
- [ ] No preference

> Notes:

---

### Q2: Input Validation Scope

Should `calculate_average()` also handle other edge cases beyond empty lists — for example, non-numeric values in the list, or a `None` argument — or is the fix strictly limited to the empty-list crash?

- [x] Empty list only
- [ ] Also handle None input
- [ ] Also handle non-numeric values
- [ ] All edge cases
- [ ] No preference

> Notes:

---

### Q3: Deployment Relevance

This is a pure Python utility function with no HTTP server, database, or external calls. The deploykit.yaml defines a web service on port 8080 with a `/health` endpoint. Should the fix be scoped to just fixing `average.py` and making tests pass, or does this also need to be wrapped in a web service (e.g., Flask/FastAPI) to satisfy the deploykit health check requirement?

- [x] Fix function only (tests pass)
- [ ] Also build HTTP service with /health endpoint
- [ ] No preference

> Notes:

---

- [x] All questions answered (check when complete)
