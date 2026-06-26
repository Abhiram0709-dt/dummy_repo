"""API route layer.

Each route function validates external input and delegates to the service
layer. Routes never touch the data-access layer directly except for simple
read-through listings.
"""
from app.services import order_service
from app.services import user_service
from app.data import store


def _response(status, **data):
    payload = {"status": status}
    payload.update(data)
    return payload


def route_create_order(payload):
    user_id = payload.get("user_id")
    items = payload.get("items")
    if not isinstance(user_id, int):
        raise ValueError("user_id must be an integer")
    if not items:
        raise ValueError("items required")
    order = order_service.create_order(user_id, items)
    return _response("created", order_id=order["id"])


def route_get_order(order_id):
    summary = order_service.get_order_summary(order_id)
    if summary is None:
        return _response("not_found")
    return _response("ok", order=summary)


def route_get_user(user_id):
    profile = user_service.get_user_profile(user_id)
    if profile is None:
        return _response("not_found")
    return _response("ok", user=profile)


def route_list_products():
    return _response("ok", products=store.list_products())
