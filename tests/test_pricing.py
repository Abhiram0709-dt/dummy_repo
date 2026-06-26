from app.services import pricing_service


def test_calculate_tax():
    assert pricing_service.calculate_tax(100.0) == 8.0


def test_line_item_total():
    # product 101 is priced at 9.99
    assert pricing_service.line_item_total(101, 2) == 19.98


def test_calculate_order_total():
    items = [{"product_id": 101, "quantity": 1}]
    total = pricing_service.calculate_order_total(items)
    assert round(total, 2) == round(9.99 * 1.08, 2)
