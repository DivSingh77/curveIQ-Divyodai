from src.cache import Cache, FIFOEvictionPolicy, LRUEvictionPolicy


def run_demo():
    print("=== LRU Demo (capacity=3) ===")
    lru = Cache(3, LRUEvictionPolicy())
    for k in ["A", "B", "C"]:
        lru.put(k, k.lower())
    print("Initial: get(A) =", lru.get("A"))
    lru.put("D", "d")  # evict B
    print("Has B?", "B" in lru)
    lru.put("E", "e")
    print("Cache now:", lru)

    print("\n=== FIFO Demo (capacity=3) ===")
    fifo = Cache(3, FIFOEvictionPolicy())
    for k in ["A", "B", "C"]:
        fifo.put(k, k.lower())
    fifo.put("D", "d")  # evict A
    print("Has A?", "A" in fifo)
    fifo.put("E", "e")  # evict B
    print("Has B?", "B" in fifo)
    print("Cache now:", fifo)

if __name__ == "__main__":
    run_demo()
