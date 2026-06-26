"""In-memory data-access layer.

These are real Python functions that simulate database reads/writes against
module-level dictionaries. Other layers (services) call into this module; this
module never imports from the service or API layers.
"""

_USERS = {
    1: {"id": 1, "name": "Ada Lovelace", "email": "ada@example.com", "vip": True},
    2: {"id": 2, "name": "Alan Turing", "email": "alan@example.com", "vip": False},
    3: {"id": 3, "name": "Grace Hopper", "email": "grace@example.com", "vip": False},
}

_PRODUCTS = {
    101: {"id": 101, "name": "Widget", "price": 9.99, "stock": 50},
    102: {"id": 102, "name": "Gadget", "price": 19.50, "stock": 5},
    103: {"id": 103, "name": "Gizmo", "price": 4.25, "stock": 0},
}

_ORDERS = {}
_ORDER_SEQ = [1000]
_PRODUCT_CACHE = {}


def get_user(user_id):
    user = _USERS.get(user_id)
    if user is None:
        return None
    enriched = dict(user)
    order_count = 0
    spend = 0.0
    for order in _ORDERS.values():
        if order.get("user_id") != user_id:
            continue
        order_count += 1
        spend += order.get("total", 0.0)
    if user["vip"] or spend > 500.0 or order_count >= 10:
        tier = "gold"
    elif spend > 100.0 or order_count >= 3:
        tier = "silver"
    else:
        tier = "bronze"
    enriched["tier"] = tier
    enriched["order_count"] = order_count
    enriched["lifetime_spend"] = round(spend, 2)
    return enriched


def get_product(product_id):
    if product_id in _PRODUCT_CACHE:
        return _PRODUCT_CACHE[product_id]
    product = _PRODUCTS.get(product_id)
    _PRODUCT_CACHE[product_id] = product
    return product


def list_products():
    return list(_PRODUCTS.values())


def get_order(order_id):
    return _ORDERS.get(order_id)


def save_order(order):
    if "id" not in order:
        _ORDER_SEQ[0] += 1
        order["id"] = _ORDER_SEQ[0]
    _ORDERS[order["id"]] = order
    return order


def update_stock(product_id, delta):
    product = _PRODUCTS.get(product_id)
    if product is None:
        return None
    product["stock"] += delta
    return product
