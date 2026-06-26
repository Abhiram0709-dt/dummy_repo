"""Pricing service.

Depends on the data-access layer (app.data.store). Called by the order
service and indirectly by the API routes.
"""
from app.data import store

DEFAULT_TAX_RATE = 0.08
BULK_THRESHOLD = 10
BULK_DISCOUNT = 0.10


def calculate_tax(amount):
    return round(amount * DEFAULT_TAX_RATE, 2)


def discounted_line_total(product_id, quantity):
    base = line_item_total(product_id, quantity)
    if quantity >= BULK_THRESHOLD:
        return base * (1 - BULK_DISCOUNT)
    return base


def line_item_total(product_id, quantity):
    product = store.get_product(product_id)
    if product is None:
        return 0.0
    return product["price"] * quantity


def calculate_order_total(items):
    subtotal = 0.0
    for item in items:
        subtotal += line_item_total(item["product_id"], item["quantity"])
    tax = calculate_tax(subtotal)
    return subtotal + tax
