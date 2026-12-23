# Theoretical Assignment: Mutation Testing

Work through this exercise **by hand** without running a mutation-testing tool.

- **Mutation testing vs. fuzzing:** Mutation testing changes the **program** (to evaluate your tests); fuzzing changes the **inputs** (to find crashes or bugs in the program).
- **Invalid mutants:** A mutation that causes a syntax error or fails to compile is **invalid** and is excluded from the mutation score.
- **Equivalent mutants:** A mutation that behaves identically to the original program for **all valid inputs** cannot be killed by any test.

---

## Scenario and Program

An NTUC FairPrice supermarket checkout system calculates the final amount a shopper pays based on their basket `subtotal` and whether they are a member (`is_member`).

**Rules:**

- **Invalid subtotal:** If `subtotal` is `$0` or less, raise `ValueError`.
- **Subtotal of `$50` or more:** `$5` discount, regardless of membership.
- **Subtotal below `$50`:**
  - FairPrice members receive a `$2` discount.
  - Non-members receive no discount (`$0`).

**Formula:** `Final Total = Subtotal - Discount`

```python
def checkout_total(subtotal, is_member):
    if subtotal <= 0:                    # Line 2
        raise ValueError("Invalid subtotal")
    if subtotal >= 50:                   # Line 4
        discount = 5                     # Line 5
    elif is_member:                      # Line 6
        discount = 2                     # Line 7
    else:
        discount = 0                     # Line 9
    return subtotal - discount           # Line 10
```




The test suite:

| Test | Call | Expected result |
|---|---|---:|
| T1 | `checkout_total(20, False)` | `20` |
| T2 | `checkout_total(20, True)` | `18` |
| T3 | `checkout_total(60, False)` | `55` | assert checkout_total(20, True) == 18    # T2
    assert checkout_total(60, False) == 55   # T3
```

---


### Suggested Exercise:

1. What is the difference between mutation testing and fuzzing?
2. Why is it sometimes difficult to achieve 100% mutation score?
3. Does killing all non-equivalent mutants mean the program is free from bugs? Explain.