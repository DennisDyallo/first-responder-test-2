# Technical Decisions: calculate_average Empty List Fix

## ADR-001: Return 0.0 for Empty List Input

**Status:** Accepted

### Context

`calculate_average()` in `average.py` performs an unconditional division by `len(numbers)`, which raises `ZeroDivisionError` when the input list is empty. The existing test `test_average_empty` asserts the function returns `0.0` for an empty list, so the expected behavior is already specified.

### Decision

Add an early-return guard at the top of `calculate_average()`:

```python
if not numbers:
    return 0.0
```

### Rationale

- The test already defines the contract: empty list → `0.0`. The fix must match that contract, not redefine it.
- `0.0` (float) is consistent with the return type for non-empty lists (`sum / len` produces a float when inputs include floats, or an int otherwise — returning `0.0` keeps the return type uniform).
- The guard is the minimal, least-surprising change. No restructuring of the function is needed.

### Trade-offs

| Option | Pro | Con |
|--------|-----|-----|
| Return `0.0` | Matches existing test; type-consistent | Semantically ambiguous (0 could be a valid average) |
| Raise `ValueError` | Semantically precise — empty list has no mean | Breaks existing test; requires callers to handle exception |
| Return `None` | Explicit "no result" signal | Changes return type; breaks callers expecting a number |

### Alternatives Rejected

**Raise `ValueError("Empty list has no average")`**
Mathematically correct — the average of an empty set is undefined. Rejected because the existing test explicitly expects `0.0`, changing this would require updating the test and all callers.

**Return `None`**
Would force callers to null-check before using the result. Rejected because it widens the return type and breaks any downstream arithmetic on the result.

**Wrap call site in try/except**
Suppresses the error at the caller rather than fixing the root cause. Rejected — fixes symptoms, not the defect.

---

## ADR-002: No Infrastructure Changes Required

**Status:** Accepted

### Context

The deployment target is Yubico infra-deploykit. The task involves modifying a single Python function with no external calls, no persistence, and no new dependencies.

### Decision

`deploykit.yaml` and `.github/workflows/deploy.yaml` are left unchanged.

### Rationale

The fix introduces no new egress hosts, no database access, no object storage, and no secrets. All existing deploykit constraints (read-only filesystem except `/tmp`, single HTTP port, `/health` endpoint) are unaffected by a pure logic change inside one function.

---

## ADR-003: No New Dependencies

**Status:** Accepted

### Decision

The fix uses only Python builtins (`len`, `not`, `return`). No new packages are introduced.

### Rationale

The existing implementation uses `sum()` and `len()` — both stdlib. The guard condition `if not numbers` is idiomatic Python for checking an empty sequence. Adding a dependency (e.g. `numpy`, `statistics`) for a two-line fix would increase surface area with zero benefit.
