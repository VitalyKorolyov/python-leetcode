from solutions.LRUcache import LRUCache


def test_get_returns_minus_one_for_a_missing_key():
    cache = LRUCache(2)

    assert cache.get(1) == -1


def test_put_stores_values_for_later_reads():
    cache = LRUCache(2)

    cache.put(1, 10)

    assert cache.get(1) == 10


def test_get_marks_a_key_as_recently_used_before_eviction():
    cache = LRUCache(2)
    cache.put(1, 10)
    cache.put(2, 20)

    assert cache.get(1) == 10

    cache.put(3, 30)

    assert cache.get(2) == -1
    assert cache.get(1) == 10
    assert cache.get(3) == 30


def test_put_updates_an_existing_key_without_using_an_extra_slot():
    cache = LRUCache(2)
    cache.put(1, 10)
    cache.put(2, 20)

    cache.put(1, 11)
    cache.put(3, 30)

    assert cache.get(1) == 11
    assert cache.get(2) == -1
    assert cache.get(3) == 30


def test_capacity_one_evicts_the_previous_key():
    cache = LRUCache(1)

    cache.put(1, 10)
    cache.put(2, 20)

    assert cache.get(1) == -1
    assert cache.get(2) == 20
