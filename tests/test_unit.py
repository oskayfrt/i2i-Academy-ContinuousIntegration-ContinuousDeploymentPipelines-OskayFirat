from src.telecom_tax import calculate_total_with_tax


def test_calculate_total_with_tax_adds_tax():
    assert calculate_total_with_tax(100.0, 0.10) == 110.0

