
"""
SESSION 25: SEARCH PERFORMANCE BENCHMARKING

Compares normal product search with cached product search.
Uses time.perf_counter() to measure execution time.
"""

import time
from functools import lru_cache


# ---------------------------------------------------------
# PRODUCT CATALOG
# ---------------------------------------------------------

PRODUCTS = [
    "Wireless Bluetooth Headphones",
    "Wired Headphones",
    "Bluetooth Speaker",
    "Gaming Mouse",
    "Laptop Backpack",
    "Smart Watch",
    "USB Headset",
    "Wireless Earbuds",
]

# Create a larger sample catalog for benchmarking
BASE_PRODUCTS = PRODUCTS.copy()

for i in range(1, 1001):
    product_name = BASE_PRODUCTS[i % len(BASE_PRODUCTS)]
    PRODUCTS.append(f"{product_name} Model {i}")


# ---------------------------------------------------------
# NORMAL SEARCH
# ---------------------------------------------------------

def normal_search(query: str) -> list[str]:
    """Search the catalog without using a cache."""

    query_tokens = set(query.lower().split())

    results = []

    for product in PRODUCTS:

        product_tokens = set(product.lower().split())

        if query_tokens.issubset(product_tokens):
            results.append(product)

    return results


# ---------------------------------------------------------
# CACHED SEARCH
# ---------------------------------------------------------

@lru_cache(maxsize=100)
def cached_search(query: str) -> tuple[str, ...]:
    """Search once and cache the result."""

    results = normal_search(query)

    # Tuple is used because cached values should be immutable
    return tuple(results)


# ---------------------------------------------------------
# BENCHMARK
# ---------------------------------------------------------

def benchmark_normal(queries: list[str]) -> float:

    start_time = time.perf_counter()

    for query in queries:
        normal_search(query)

    end_time = time.perf_counter()

    return end_time - start_time


def benchmark_cached(queries: list[str]) -> float:

    # Clear cache before measuring
    cached_search.cache_clear()

    start_time = time.perf_counter()

    for query in queries:
        cached_search(query)

    end_time = time.perf_counter()

    return end_time - start_time


# ---------------------------------------------------------
# MAIN
# ---------------------------------------------------------

def main():

    print("=" * 65)
    print("SESSION 25: SEARCH PERFORMANCE BENCHMARK")
    print("=" * 65)

    # Ten different queries repeated 20 times
    unique_queries = [
        "wireless",
        "headphones",
        "bluetooth",
        "speaker",
        "gaming",
        "mouse",
        "laptop",
        "backpack",
        "smart",
        "watch",
    ]

    queries = unique_queries * 20

    print("\nBenchmark Configuration")
    print("-" * 65)
    print(f"Catalog size: {len(PRODUCTS)} products")
    print(f"Unique queries: {len(unique_queries)}")
    print(f"Total requests: {len(queries)}")

    # Run normal search benchmark
    normal_time = benchmark_normal(queries)

    # Run cached search benchmark
    cached_time = benchmark_cached(queries)

    stats = cached_search.cache_info()

    normal_average = normal_time / len(queries)
    cached_average = cached_time / len(queries)

    speedup = (
        normal_time / cached_time
        if cached_time > 0
        else 0.0
    )

    hit_rate = (
        stats.hits / (stats.hits + stats.misses) * 100
        if stats.hits + stats.misses > 0
        else 0.0
    )

    # -----------------------------------------------------
    # RESULTS
    # -----------------------------------------------------

    print("\nBenchmark Results")
    print("-" * 65)

    print(f"Normal search time: {normal_time:.6f} seconds")
    print(f"Cached search time: {cached_time:.6f} seconds")

    print(f"Normal average: {normal_average * 1000:.4f} ms/request")
    print(f"Cached average: {cached_average * 1000:.4f} ms/request")

    print(f"Speedup: {speedup:.2f}x")

    print("\nCache Statistics")
    print("-" * 65)

    print(f"Cache hits: {stats.hits}")
    print(f"Cache misses: {stats.misses}")
    print(f"Cache size: {stats.currsize}")
    print(f"Cache hit rate: {hit_rate:.2f}%")

    # -----------------------------------------------------
    # VERIFICATION
    # -----------------------------------------------------

    print("\n" + "=" * 65)
    print("SESSION 25: VERIFICATION")
    print("=" * 65)

    print("\nTest 1: Total request count")
    print("Passed:", len(queries) == 200)

    print("\nTest 2: Cache misses")
    print("Passed:", stats.misses == 10)

    print("\nTest 3: Cache hits")
    print("Passed:", stats.hits == 190)

    print("\nTest 4: Cache hit rate")
    print("Passed:", hit_rate == 95.0)

    print("\nTest 5: Cached results match normal search")

    correct_results = all(
        list(cached_search(query)) == normal_search(query)
        for query in unique_queries
    )

    print("Passed:", correct_results)

    print("\nSession 25 completed.")


if __name__ == "__main__":
    main()
