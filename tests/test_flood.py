from sentinel.services.flood import FloodGuard


def test_flood_detected_after_limit():
    guard = FloodGuard(3, 5)
    assert not guard.is_flood(1, 7, 0)
    assert not guard.is_flood(1, 7, 1)
    assert not guard.is_flood(1, 7, 2)
    assert guard.is_flood(1, 7, 3)


def test_old_events_expire():
    guard = FloodGuard(2, 5)
    guard.is_flood(1, 7, 0)
    guard.is_flood(1, 7, 1)
    assert not guard.is_flood(1, 7, 6.1)


def test_users_and_chats_are_isolated():
    guard = FloodGuard(1, 5)
    assert not guard.is_flood(1, 7, 0)
    assert not guard.is_flood(2, 7, 0)
    assert not guard.is_flood(1, 8, 0)
