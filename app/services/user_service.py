"""User service.

Thin service over the data-access layer for user profile reads.
"""
from app.data import store


def get_user_profile(user_id):
    user = store.get_user(user_id)
    if user is None:
        return None
    return {"id": user["id"], "name": user["name"], "vip": user["vip"]}
