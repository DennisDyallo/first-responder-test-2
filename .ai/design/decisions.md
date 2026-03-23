# Technical Decisions: Empty List Guard for calculate_average()

## ADR-001: Guard Clause with Early Return for Empty Input

**Status:** Accepted

**Context:** `calculate_average()` crashes with `ZeroDivisionError` when passed an empty list, because `sum([]) / len([])` divides by zero.

**Decision:** Add a guard clause `if not numbers: return 0.0` at the top of the function body.

**Rationale:**
- Single line of code — minimal change surface, minimal regression risk
- Early return keeps the happy path unindented and unchanged
- `if not numbers` is idiomatic Python for checking empty sequences (covers `[]`, `()`, and other empty iterables that have falsy behavior)

**Trade-offs:**
- Returning `0.0` is a **silent default** rather than an explicit error. This is acceptable here because the function is a simple utility and callers expect a numeric return, but it does mean callers cannot distinguish "average of empty set" from "average that happens to be zero"
- No logging or warning on empty input — keeps the function pure and side-effect-free

---

## ADR-002: Return Value for Empty Input — 0.0 vs None vs Exception

**Status:** Accepted (0.0 chosen)

**Context:** Three reasonable behaviors exist for `calculate_average([])`:

| Option | Return | Caller Impact |
|--------|--------|---------------|
| **A: Return `0.0`** | `float` | No caller changes needed. Consistent return type. |
| **B: Return `None`** | `Optional[float]` | Every caller must handle `None`. Signature changes. |
| **C: Raise `ValueError`** | N/A | Every caller must try/except. Explicit but disruptive. |

**Decision:** Option A — return `0.0`.

**Rationale:**
- Preserves the existing function signature (`list -> float`)
- Zero is the additive identity — returning it for an empty collection is a common convention (e.g., `sum([])` returns `0` in Python)
- Least disruptive to existing callers
- Matches the stated requirement

**Alternatives rejected:**
- **`None`** — changes the return type contract, forces all callers to add null checks, over-engineered for this use case
- **`ValueError`** — mathematically defensible (mean of empty set is undefined), but adds exception handling burden to callers for a case that has a reasonable default. Would be the right choice in a statistics library; overkill for a simple utility

---

## ADR-003: No Type Hint or Signature Changes

**Status:** Accepted

**Context:** The fix could be an opportunity to add type hints (e.g., `def calculate_average(numbers: list[float]) -> float`).

**Decision:** Keep the existing signature unchanged.

**Rationale:**
- Scope discipline — the task is a bug fix, not a refactor
- Adding type hints is a separate concern with its own review surface
- No functional impact on the fix

---

## ADR-004: Verify with Existing Test Suite

**Status:** Accepted

**Context:** `test_average.py` already exists. The fix should be validated by running the existing tests rather than writing new ones.

**Decision:** Run `test_average.py` as the verification step. If it already contains an empty-list test case, the fix is validated directly. If not, the existing tests confirm no regression.

**Rationale:**
- The test file is provided and owned by the project — modifying tests is outside the scope of this bug fix
- Running existing tests is the simplest verification path
