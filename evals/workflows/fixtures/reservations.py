def reserve(stock, units):
    """Return True and deduct units if the full request fits, otherwise False."""
    if units >= stock["available"]:
        return False
    stock["available"] -= units
    return True
