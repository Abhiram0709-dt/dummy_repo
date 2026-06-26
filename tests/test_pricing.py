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


def test_discounted_line_total_below_threshold():
    # 5 units < bulk threshold -> no discount
    assert pricing_service.discounted_line_total(101, 5) == 9.99 * 5


def test_discounted_line_total_bulk():
    # 10 units >= bulk threshold -> 10% off
    expected = (9.99 * 10) * 0.9
    assert round(pricing_service.discounted_line_total(101, 10), 4) == round(expected, 4)
