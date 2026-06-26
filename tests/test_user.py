from app.services import user_service


def test_get_user_profile_known():
    profile = user_service.get_user_profile(1)
    assert profile == {"id": 1, "name": "Ada Lovelace", "vip": True}


def test_get_user_profile_non_vip():
    profile = user_service.get_user_profile(2)
    assert profile["vip"] is False


def test_get_user_profile_unknown():
    assert user_service.get_user_profile(9999) is None
