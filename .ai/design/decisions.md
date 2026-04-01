# Technical Decisions: calculate_average Empty List Fix

## ADR-001: Return 0.0 for Empty List Input

**Status:** Accepted  
**Date:** 2026-04-02

### Context

`calculate_average()` in `average.py` raises `ZeroDivisionError` when called with an empty list because `len([]) == 0` causes a division by zero. The test suite has a test case asserting `calculate_average([]) == 0.0` that was failing.

### Decision

Add an early-return guard at the top of the function:

```python
if len(numbers) == 0:
    return 0.0
```

### Rationale

- The test suite explicitly asserts `0.0` as the expected result for an empty list, making this the required contract.
- Returning `0.0` (float) is consistent with the return type of the non-empty path (`sum / len` produces a float).
- The guard is placed before any computation, so it adds zero overhead to the common case.

### Alternatives Rejected

| Alternative | Reason Rejected |
|-------------|-----------------|
| Raise `ValueError` on empty input | Would require changing the test assertion and callers. The existing test contract specifies `0.0`. |
| Return `None` | Type-inconsistent with the float return on the non-empty path. Would break callers doing arithmetic on the result. |
| Wrap in `try/except ZeroDivisionError` | Catches the symptom rather than expressing intent. Slightly less readable and marginally slower. |
| Return `float('nan')` | Mathematically defensible but not what the test asserts. NaN propagates silently and is harder to check. |

### Trade-offs

- **Chosen:** `0.0` is a valid float, consistent with the return type, and matches the specified test contract.
- **Accepted risk:** Callers that pass an empty list will not be alerted that no data was provided. This is acceptable given the function's scope as a simple utility with no domain-level error handling requirement.

---

## ADR-002: No Infrastructure Changes Required

**Status:** Accepted  
**Date:** 2026-04-02

### Context

The deployment target is Yubico infra-deploykit. A review of `deploykit.yaml` was required before any code changes.

### Decision

`deploykit.yaml` and `.github/workflows/deploy.yaml` are left unchanged.

### Rationale

The fix is confined to a single Python function. It:
- Makes no external network calls → no new `egressFQDNs` needed.
- Uses no database or object storage → `infrastructure.database` and `infrastructure.bucket` remain unset.
- Introduces no new secrets → `infrastructure.secrets` unchanged.
- Adds no new components or services.
- Requires no additional environment variables.

### Trade-offs

None. The existing deployment configuration is sufficient for the scope of this change.
