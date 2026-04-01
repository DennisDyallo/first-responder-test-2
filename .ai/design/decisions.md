# Technical Decisions

## ADR-001: Return 0.0 for empty list instead of raising an exception

**Status:** Accepted

**Context:**
`calculate_average([])` crashes with `ZeroDivisionError` because `len([])` is `0` and Python evaluates `sum([]) / len([])` as `0 / 0`. The test suite defines the expected behavior: an empty list should return `0.0`.

**Decision:**
Add an early return guard (`if not numbers: return 0.0`) rather than raising a `ValueError` or returning `None`.

**Alternatives considered:**

| Alternative | Rejected because |
|-------------|-----------------|
| Raise `ValueError` on empty input | The existing test suite asserts `calculate_average([]) == 0.0`. Raising an exception would break the defined contract and require callers to add try/except handling for a common edge case. |
| Return `None` | Changes the return type from `float` to `Optional[float]`, forcing every caller to handle a `None` check. A numeric function should return a numeric value. |
| Return `float('nan')` | Semantically interesting (the average of nothing is undefined), but `NaN != NaN` in Python, making equality assertions impossible. Violates test contract. |
| Use `statistics.mean()` from stdlib | `statistics.mean([])` raises `StatisticsError` on empty input — same crash, different exception. Would add an import for no benefit and still require a guard clause. |

**Trade-offs:**
- Returning `0.0` is a silent identity value. A caller cannot distinguish "the average was actually zero" from "there were no elements." For this use case (a utility function with a clear test contract), this is acceptable. If the function were part of a data pipeline where empty-set detection mattered, raising an exception would be preferable.
- The guard clause adds one branch. This is negligible complexity and improves robustness.

---

## ADR-002: Fix in-place rather than restructure

**Status:** Accepted

**Context:**
The project is a single-file Python module (`average.py`) with a co-located test file. The fix is a one-line guard clause.

**Decision:**
Modify the existing function in `average.py` with a minimal diff. Do not reorganize the project, add type hints, introduce a package structure, or refactor the function signature.

**Alternatives considered:**

| Alternative | Rejected because |
|-------------|-----------------|
| Wrap in a package with `__init__.py` | Unnecessary for a single-module utility. Adds structure without value. |
| Add type annotations (`def calculate_average(numbers: list[float]) -> float`) | Out of scope. The existing code has no type hints; adding them is a separate concern that should not be bundled with a bug fix. |
| Add input validation (e.g., reject non-numeric elements) | Gold-plating. No test requires it, no bug report requests it. Defensive validation should be driven by actual failure modes, not speculation. |

**Trade-offs:**
- A minimal fix is easy to review and low-risk, but does not address potential future edge cases (non-numeric inputs, `None` in list). This is intentional — the scope is the reported bug only.

---

## ADR-003: No changes to deploykit.yaml

**Status:** Accepted

**Context:**
The deployment descriptor defines a single component with a health check on port 8080 and no egress. The bug fix is a pure function correction with no I/O, no network calls, and no new dependencies.

**Decision:**
Leave `deploykit.yaml` unchanged. Do not modify `name`, `team`, `subdomain`, or any other field.

**Rationale:**
- No new external hosts are contacted — `egressFQDNs` stays empty.
- No database, bucket, or secrets are needed.
- No new environment variables are consumed.
- The `port`, `healthCheck`, and component structure are unrelated to the fix.

Changing deployment configuration for a pure logic fix would introduce unnecessary risk and violate the principle of minimal blast radius.
