# Theoretical Assignment: Structural Testing

Work through this exercise **by hand**, without running the program or a coverage tool.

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
def checkout_total(subtotal, is_member):  # Line 1
    if subtotal <= 0:                    # Line 2
        raise ValueError("Invalid subtotal")  # Line 3
    if subtotal >= 50:                   # Line 4
        discount = 5                     # Line 5
    elif is_member:                      # Line 6
        discount = 2                     # Line 7
    else:                                # Line 8
        discount = 0                     # Line 9
    return subtotal - discount           # Line 10
```

Assume `subtotal` is a number and `is_member` is a Boolean.

The test suite:

| Test | Call | Expected result |
|---|---|---:|
| T1 | `checkout_total(20, False)` | `20` |
| T2 | `checkout_total(20, True)` | `18` |
| T3 | `checkout_total(60, False)` | `55` |


Suggested Exercise:

1. Trace the Code: For each test case, identify which lines of code are executed. Show for each if condition that is checked, state whether it is True or False.  E.g 2(False) -> 4(false) -> 6(False) -> 9 -> 10 

2. Statement Coverage: List the lines of code that were executed and those that were not. Calculate the statement coverage percentage. i.e Number of covered branches by the test/Total possible branches  * 100

3. Branch Coverage: Identify which True and False paths were taken and which were not (on the if and if else conditions). Calculate the branch coverage percentage i.e covered paths by the test/total path possible  * 100




