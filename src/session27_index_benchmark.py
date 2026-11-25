
import re
import time
import random


print("=" * 65)
print("SESSION 27: LINEAR SEARCH VS INVERTED INDEX")
print("=" * 65)


# --------------------------------------------------
# 1. CREATE A LARGE PRODUCT CATALOG
# --------------------------------------------------

base_products = [
    "Wireless Bluetooth Headphones",
    "Wired Headphones",
    "Bluetooth Speaker",
    "Gaming Mouse",
    "Laptop Backpack",
    "Smart Watch",
    "USB Headset",
    "Wireless Earbuds",
]

products = []

for i in range(10000):
    name = base_products[i % len(base_products)]

    products.append({
        "product_id": f"P{i + 1:05d}",
        "name": name,
    })

print(f"\nTotal products: {len(products)}")


# --------------------------------------------------
# 2. TOKENIZATION
# --------------------------------------------------

def tokenize(text):
    return re.findall(r"[a-z0-9]+", text.lower())


# --------------------------------------------------
# 3. LINEAR SEARCH
# --------------------------------------------------

def linear_search(query):
    query_words = tokenize(query)

    results = []

    for product in products:
        product_words = tokenize(product["name"])

        if all(word in product_words for word in query_words):
            results.append(product["product_id"])

    return results


# --------------------------------------------------
# 4. BUILD INVERTED INDEX
# --------------------------------------------------

def build_index():
    index = {}

    for product in products:
        words = tokenize(product["name"])

        for word in words:
            if word not in index:
                index[word] = set()

            index[word].add(product["product_id"])

    return index


inverted_index = build_index()

print(f"Index terms: {len(inverted_index)}")


# --------------------------------------------------
# 5. SEARCH USING INVERTED INDEX
# --------------------------------------------------

def index_search(query):
    query_words = list(dict.fromkeys(tokenize(query)))

    if not query_words:
        return []

    postings = []

    for word in query_words:
        product_ids = inverted_index.get(word, set())

        if not product_ids:
            return []

        postings.append(product_ids)

    result_ids = set.intersection(*postings)

    return sorted(result_ids)


# --------------------------------------------------
# 6. VERIFY BOTH SEARCH METHODS
# --------------------------------------------------

query = "wireless headphones"

linear_results = linear_search(query)
index_results = index_search(query)

print("\nCorrectness Check")
print("-" * 65)

print(f"Query: {query}")
print(f"Linear search results: {len(linear_results)}")
print(f"Index search results: {len(index_results)}")

print(
    "Results match:",
    set(linear_results) == set(index_results)
)

assert set(linear_results) == set(index_results)


# --------------------------------------------------
# 7. PERFORMANCE BENCHMARK
# --------------------------------------------------

queries = [
    "wireless",
    "headphones",
    "bluetooth speaker",
    "gaming mouse",
    "laptop backpack",
    "smart watch",
    "usb headset",
    "wireless earbuds",
]

random.seed(42)

benchmark_queries = [
    random.choice(queries)
    for _ in range(500)
]


# Measure linear search
start = time.perf_counter()

for query in benchmark_queries:
    linear_search(query)

linear_time = time.perf_counter() - start


# Measure inverted index search
start = time.perf_counter()

for query in benchmark_queries:
    index_search(query)

index_time = time.perf_counter() - start


# --------------------------------------------------
# 8. DISPLAY RESULTS
# --------------------------------------------------

print("\nPerformance Benchmark")
print("-" * 65)

print(f"Benchmark queries: {len(benchmark_queries)}")
print(f"Linear search time: {linear_time:.6f} seconds")
print(f"Index search time:  {index_time:.6f} seconds")

if index_time > 0:
    speedup = linear_time / index_time

    print(f"Speedup: {speedup:.2f}x")


# --------------------------------------------------
# 9. FIXTURE TESTS
# --------------------------------------------------

print("\nFixture Tests")
print("-" * 65)

tests = [
    (
        "Linear and index results match",
        set(linear_search("wireless headphones"))
        == set(index_search("wireless headphones")),
    ),
    (
        "Wireless search returns results",
        len(index_search("wireless")) > 0,
    ),
    (
        "Unknown query returns empty",
        index_search("unknownword") == [],
    ),
    (
        "Empty query returns empty",
        index_search("") == [],
    ),
    (
        "Index contains wireless",
        "wireless" in inverted_index,
    ),
    (
        "Index contains headphones",
        "headphones" in inverted_index,
    ),
]

passed = 0

for test_name, success in tests:
    print(f"{test_name}: {success}")

    if success:
        passed += 1

print(f"\nTests passed: {passed}/{len(tests)}")

assert passed == len(tests)

print("\nSession 27 completed successfully.")
