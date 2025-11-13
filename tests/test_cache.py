from src.cache import Cache, FIFOEvictionPolicy, LRUEvictionPolicy


def assert_eq(a, b, msg=""):
    if a != b:
        raise AssertionError(f"{a!r} != {b!r}. {msg}")

def test_basic_get_put():
    c = Cache(2, LRUEvictionPolicy())
    c.put("x", 1)
    c.put("y", 2)
    assert_eq(c.get("x"), 1)
    assert_eq(c.get("y"), 2)
    assert_eq(c.get("z"), None)

def test_lru_eviction():
    c = Cache(2, LRUEvictionPolicy())
    c.put("A", 1)
    c.put("B", 2)
    c.get("A")
    c.put("C", 3)  # evict B
    assert_eq("B" in c, False)
    assert_eq("A" in c, True)

def test_fifo_eviction():
    c = Cache(2, FIFOEvictionPolicy())
    c.put("A", 1)
    c.put("B", 2)
    c.get("A")
    c.put("C", 3)  # evict A
    assert_eq("A" in c, False)
    assert_eq("B" in c, True)

def test_updates_behavior():
    lru = Cache(2, LRUEvictionPolicy())
    lru.put("k", 1)
    lru.put("m", 2)
    lru.put("k", 42)
    lru.put("x", 3)
    assert_eq("m" in lru, False)

    fifo = Cache(2, FIFOEvictionPolicy())
    fifo.put("k", 1)
    fifo.put("m", 2)
    fifo.put("k", 42)
    fifo.put("x", 3)
    assert_eq("k" in fifo, False)

def test_capacity_one():
    c = Cache(1, LRUEvictionPolicy())
    c.put("a", 1)
    c.put("b", 2)
    assert_eq("a" in c, False)
    assert_eq("b" in c, True)

if __name__ == "__main__":
    test_basic_get_put()
    test_lru_eviction()
    test_fifo_eviction()
    test_updates_behavior()
    test_capacity_one()
    print("All tests passed ✅")
