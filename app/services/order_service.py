"""Order service.

Orchestrates the data-access layer and the pricing service. Called by the
API route layer.
"""
from app.data import store
from app.services import pricing_service


def create_order(user_id, items):
    """Create and persist an order for a known user. Raises on unknown user."""
    user = store.get_user(user_id)
    if user is None:
        raise ValueError("unknown user")
    total = pricing_service.calculate_order_total(items)
    order = {"user_id": user_id, "items": items, "total": total}
    return store.save_order(order)


def get_order_summary(order_id):
    """Return a display summary for an order, or None if it does not exist."""
    order = store.get_order(order_id)
    if order is None:
        return None
    products = []
    for item in order["items"]:
        product = store.get_product(item["product_id"])
        products.append({"name": product["name"], "quantity": item["quantity"]})
    return {"id": order["id"], "products": products, "total": order["total"]}
