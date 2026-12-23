def checkout_total(subtotal, is_member):
    if subtotal <= 0:
        raise ValueError("Invalid subtotal")
    if subtotal >= 50:
        discount = 5
    elif is_member:
        discount = 2
    else:
        discount = 0
    return subtotal - discount

# Tests Suites
def test_checkout_total():
    assert checkout_total(20, False) == 20   # T1
    assert checkout_total(20, True) == 18    # T2
    assert checkout_total(60, False) == 55   # T3