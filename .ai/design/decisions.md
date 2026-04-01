# Technical Decisions: calculate_average Empty List Fix

## ADR-001: Return 0.0 for Empty List Input

**Status:** Accepted  
**Date:** 2026-04-01

### Context

`calculate_average()` in `average.py` raises `ZeroDivisionError` when called with an empty list because it performs `sum(numbers) / len(numbers)` without guarding against `len(numbers) == 0`. The requirement is to handle empty input gracefully.

### Decision

Add an early return of `0.0` when the input list is empty:

```python
if len(numbers) == 0:
    return 0.0
```

### Rationale

- `0.0` is the least surprising sentinel for "no data" in a numeric averaging context — it preserves the float return type and avoids introducing a new type (e.g. `None` or `Optional[float]`).
- The fix is local to the empty-list branch; the existing code path for non-empty lists is unchanged.
- No callers need updating — the return type contract (`float`) is preserved.

### Alternatives Rejected

| Alternative | Reason Rejected |
|-------------|-----------------|
| Raise `ValueError` on empty input | Would break existing callers silently and shifts the burden to every call site; the spec explicitly requires returning `0.0`. |
| Return `None` | Changes the return type to `Optional[float]`, requiring callers to handle `None`; over-engineered for this scope. |
| Return `float('nan')` | Semantically more correct mathematically but violates the explicit spec requirement and surprises most callers. |
| Validate input in callers | Pushes the same guard to every call site; violates DRY and contradicts the single-responsibility of the function. |

### Trade-offs

- **`0.0` is mathematically debatable** — the mean of an empty set is undefined, not zero. However, the spec is explicit, and a defined sentinel is more useful than an exception in most application contexts.
- **No interface change** — the fix is purely internal. This is the right scope: a one-line guard, no new dependencies, no signature change.

---

## ADR-002: No Infrastructure Changes

**Status:** Accepted  
**Date:** 2026-04-01

### Context

The fix is a pure in-memory computation change. `deploykit.yaml` and `.github/workflows/deploy.yaml` already exist with correct structure.

### Decision

Do not modify `deploykit.yaml` or `.github/workflows/deploy.yaml`.

### Rationale

The fix introduces no external calls, no new services, no secrets, no database access, and no object storage. None of the deploykit modification triggers apply:

- No new `egressFQDNs` — function is pure, no network I/O.
- No `infrastructure.database` — no persistence.
- No `infrastructure.bucket` — no object storage.
- No new `secrets` — no credentials.
- No new `env` keys — no configuration.

### Trade-offs

None. Modifying deployment config unnecessarily introduces risk with zero benefit.

---

## ADR-003: Test Coverage via Existing pytest Suite

**Status:** Accepted  
**Date:** 2026-04-01

### Context

`test_average.py` uses pytest. A `test_average_empty` test case asserting `calculate_average([]) == 0.0` is required to verify the fix.

### Decision

Add a single test function `test_average_empty` to `test_average.py` that asserts `calculate_average([]) == 0.0`.

### Rationale

- One test case is sufficient — the empty-list branch is a single, deterministic code path.
- No new test infrastructure is needed; pytest is already in use.
- The test is co-located with existing tests, following the established pattern.

### Alternatives Rejected

| Alternative | Reason Rejected |
|-------------|-----------------|
| Parametrize into existing tests | Obscures intent; a dedicated test function makes the empty-list contract explicit and readable. |
| Property-based testing | Over-engineered for a single deterministic guard; adds a dependency (`hypothesis`) for no gain here. |
