
"""
SESSION 24: SEARCH RESULTS CACHING USING LRU

Uses OrderedDict to store recent search results.
When the cache is full, the least recently used item is removed.
"""

from collections import OrderedDict


# ---------------------------------------------------------
# LRU CACHE
# ---------------------------------------------------------

class LRUCache:

    def __init__(self, capacity: int = 3):
        if capacity <= 0:
            raise ValueError("Cache capacity must be positive")

        self.capacity = capacity
        self.cache = OrderedDict()

        self.hits = 0
        self.misses = 0

    def get(self, key: str):
        """Return cached value and mark it recently used."""

        if key not in self.cache:
            self.misses += 1
            return None

        self.hits += 1

        # Move recently accessed key to the end
        self.cache.move_to_end(key)

        return self.cache[key]

    def put(self, key: str, value) -> None:
        """Insert or update a cache entry."""

        if key in self.cache:
            self.cache.move_to_end(key)

        self.cache[key] = value

        # Remove least recently used item
        if len(self.cache) > self.capacity:
            removed_key, removed_value = (
                self.cache.popitem(last=False)
            )

            print(f"Evicted from cache: {removed_key}")

    def display(self) -> None:
        """Display cache from least to most recently used."""

        print("Cache order (LRU -> MRU):")

        for key, value in self.cache.items():
            print(f"{key}: {value}")

    def statistics(self) -> dict:
        total_requests = self.hits + self.misses

        hit_rate = (
            self.hits / total_requests * 100
            if total_requests > 0
            else 0.0
        )

        return {
            "hits": self.hits,
            "misses": self.misses,
            "hit_rate": hit_rate,
            "size": len(self.cache),
        }


# ---------------------------------------------------------
# MOCK SEARCH FUNCTION
# ---------------------------------------------------------

def search_products(query: str) -> list[str]:
    """Simulate a product search."""

    print(f"Executing actual search for: {query}")

    product_database = {
        "wireless headphones": [
            "Wireless Bluetooth Headphones",
            "Wireless Earbuds",
        ],
        "gaming mouse": [
            "Gaming Mouse",
        ],
        "bluetooth speaker": [
            "Bluetooth Speaker",
        ],
        "laptop backpack": [
            "Laptop Backpack",
        ],
    }

    return product_database.get(query.lower(), [])


# ---------------------------------------------------------
# CACHED SEARCH
# ---------------------------------------------------------

def cached_search(
    cache: LRUCache,
    query: str,
) -> list[str]:

    normalized_query = query.lower().strip()

    cached_result = cache.get(normalized_query)

    if cached_result is not None:
        print(f"Cache HIT: {normalized_query}")
        return cached_result

    print(f"Cache MISS: {normalized_query}")

    results = search_products(normalized_query)

    cache.put(normalized_query, results)

    return results


# ---------------------------------------------------------
# TESTS
# ---------------------------------------------------------

def main():

    print("=" * 65)
    print("SESSION 24: SEARCH RESULTS CACHING")
    print("=" * 65)

    cache = LRUCache(capacity=3)

    print("\nSearch 1")
    cached_search(cache, "wireless headphones")

    print("\nSearch 2")
    cached_search(cache, "gaming mouse")

    print("\nSearch 3")
    cached_search(cache, "bluetooth speaker")

    print("\nSearch 4: Repeat first query")
    cached_search(cache, "wireless headphones")

    print("\nSearch 5: Insert new query")
    cached_search(cache, "laptop backpack")

    print("\nCurrent Cache")
    print("-" * 65)
    cache.display()

    # -----------------------------------------------------
    # VERIFICATION
    # -----------------------------------------------------

    print("\n" + "=" * 65)
    print("SESSION 24: VERIFICATION")
    print("=" * 65)

    stats = cache.statistics()

    print("\nTest 1: Cache capacity")
    print("Passed:", len(cache.cache) <= cache.capacity)

    print("\nTest 2: Cache hit")
    print("Passed:", stats["hits"] == 1)

    print("\nTest 3: Cache misses")
    print("Passed:", stats["misses"] == 4)

    print("\nTest 4: LRU eviction")
    print(
        "Passed:",
        "gaming mouse" not in cache.cache,
    )

    print("\nTest 5: Recently used item retained")
    print(
        "Passed:",
        "wireless headphones" in cache.cache,
    )

    print("\nTest 6: Hit rate")
    print(
        "Passed:",
        stats["hit_rate"] == 20.0,
    )

    print("\nCache Statistics")
    print(f"Hits: {stats['hits']}")
    print(f"Misses: {stats['misses']}")
    print(f"Hit rate: {stats['hit_rate']:.2f}%")

    print("\nSession 24 completed.")


if __name__ == "__main__":
    main()
