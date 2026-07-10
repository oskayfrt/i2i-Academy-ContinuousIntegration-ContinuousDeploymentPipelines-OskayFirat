def calculate_total_with_tax(amount: float, tax_rate: float = 0.10) -> float:
    """Return the final telecom service price after tax."""
    if amount < 0:
        raise ValueError("amount must be greater than or equal to zero")

    if tax_rate < 0:
        raise ValueError("tax_rate must be greater than or equal to zero")

    return round(amount * (1 + tax_rate), 2)

