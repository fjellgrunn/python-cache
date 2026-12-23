from pathlib import Path

import pytest
from fjell_types import Invalid, loads

from fjell_cache import Cache, CachedStore

ITEMS = loads((Path(__file__).parent.parent / "fixtures/items.json").read_text())
ENTRY = ITEMS[2]


class Source:
    def __init__(self):
        self.calls = []
        self.items = {i.key: i for i in ITEMS}

    def get(self, key):
        self.calls.append(key)
        return self.items.get(key)

    def create(self, item):
        self.items[item.key] = item

    def replace(self, old, new):
        self.items[old.key] = new
        raise TimeoutError

    def remove(self, old):
        self.items.pop(old.key)


def test_expiry_and_lru():
    tick = [0]
    db = Source()
    c = Cache(db, ttl=2, capacity=2, clock=lambda: tick[0])
    a, b, d = [i.key for i in ITEMS[:3]]
    for key in [a, b, a, d, b]:
        assert c.get(key) == db.items[key]
    assert db.calls == [a, b, d, b]
    db.items.pop(b)
    tick[0] = 1
    assert c.get(b) == ITEMS[1]
    tick[0] = 2
    assert c.get(b) is None
    c.invalidate()
    assert c.get(d) == ENTRY
    for duration in [0, False, -1, float("nan"), float("inf")]:
        with pytest.raises(Invalid):
            Cache(db, ttl=duration)
    with pytest.raises(Invalid):
        Cache(db, capacity=0)


def test_write_through():
    db = Source()
    c = CachedStore(db)
    assert c.get(ENTRY.key) == ENTRY
    new = ENTRY.with_fields(revision=2)
    with pytest.raises(TimeoutError):
        c.replace(ENTRY, new)
    assert c.get(ENTRY.key) == new
    c.remove(new)
    assert c.get(ENTRY.key) is None
    c.create(ENTRY)
    c.invalidate(ENTRY.key)
    assert db.get(ENTRY.key) == c.get(ENTRY.key) == ENTRY


def test_invalidate_during_load_prevents_stale_fill():
    class DuringRead:
        calls = 0

        def get(self, key):
            self.calls += 1
            if self.calls == 1:
                cache.invalidate(key)
                return ENTRY
            return None

    cache = Cache(DuringRead())
    assert cache.get(ENTRY.key) == ENTRY
    assert cache.get(ENTRY.key) is None


def test_mismatched_reader():
    class Wrong:
        def get(self, key):
            return ITEMS[0]

    with pytest.raises(Invalid):
        Cache(Wrong()).get(ENTRY.key)
