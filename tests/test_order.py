from app.services import order_service


def test_create_order():
    order = order_service.create_order(1, [{"product_id": 101, "quantity": 2}])
    assert order["id"] >= 1001
    assert order["total"] > 0


def test_get_order_summary():
    order = order_service.create_order(1, [{"product_id": 102, "quantity": 1}])
    summary = order_service.get_order_summary(order["id"])
    assert summary["id"] == order["id"]
    assert summary["products"][0]["name"] == "Gadget"
