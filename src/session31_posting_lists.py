
from dataclasses import dataclass
from time import perf_counter
from math import isqrt
import re


print("=" * 65)
print("SESSION 31: POSTING LISTS AND INDEX COMPRESSION")
print("=" * 65)


# --------------------------------------------------
# 1. PRODUCT FIXTURE
# --------------------------------------------------

@dataclass
class Product:
    product_id: str
    name: str
    category: str


products = [
    Product("P101", "Wireless Bluetooth Headphones", "Audio"),
    Product("P102", "Wired Headphones", "Audio"),
    Product("P103", "Bluetooth Speaker", "Audio"),
    Product("P104", "Gaming Mouse", "Electronics"),
    Product("P105", "Laptop Backpack", "Bags"),
    Product("P106", "Smart Watch", "Wearables"),
    Product("P107", "USB Headset", "Audio"),
    Product("P108", "Wireless Earbuds", "Audio"),
]


def tokenize(text):
    return re.findall(r"[a-z0-9]+", text.lower())


# --------------------------------------------------
# 2. ASSIGN DOCUMENT IDS
# --------------------------------------------------

# Each product receives a numeric document ID.
# Numeric IDs make posting lists easier to compress.

doc_id_to_product = {
    index: product
    for index, product in enumerate(products, start=1)
}

product_to_doc_id = {
    product.product_id: doc_id
    for doc_id, product in doc_id_to_product.items()
}


# --------------------------------------------------
# 3. BUILD SORTED POSTING LISTS
# --------------------------------------------------

def build_postings(products):
    postings = {}

    for doc_id, product in enumerate(products, start=1):
        words = set(tokenize(product.name))

        for word in words:
            postings.setdefault(word, []).append(doc_id)

    # Posting lists are sorted by document ID.
    for word in postings:
        postings[word].sort()

    return postings


start_time = perf_counter()

postings = build_postings(products)

build_time = perf_counter() - start_time


print("\nSorted Posting Lists")
print("-" * 65)

for word in sorted(postings):
    print(f"{word:15} -> {postings[word]}")


# --------------------------------------------------
# 4. AND QUERY USING POSTING INTERSECTION
# --------------------------------------------------

def intersect_postings(left, right):
    """Intersect two sorted posting lists."""

    i = 0
    j = 0
    result = []
    comparisons = 0

    while i < len(left) and j < len(right):
        comparisons += 1

        if left[i] == right[j]:
            result.append(left[i])
            i += 1
            j += 1

        elif left[i] < right[j]:
            i += 1

        else:
            j += 1

    return result, comparisons


def search_and(query):
    words = list(dict.fromkeys(tokenize(query)))

    if not words:
        return [], 0

    if any(word not in postings for word in words):
        return [], 0

    result = postings[words[0]][:]
    total_comparisons = 0

    for word in words[1:]:
        result, comparisons = intersect_postings(
            result,
            postings[word]
        )

        total_comparisons += comparisons

        if not result:
            break

    return result, total_comparisons


# --------------------------------------------------
# 5. GAP ENCODING AND DECODING
# --------------------------------------------------

def gap_encode(posting_list):
    """Store differences between consecutive document IDs."""

    gaps = []
    previous = 0

    for doc_id in posting_list:
        gaps.append(doc_id - previous)
        previous = doc_id

    return gaps


def gap_decode(gaps):
    """Restore document IDs from gaps."""

    posting_list = []
    current = 0

    for gap in gaps:
        current += gap
        posting_list.append(current)

    return posting_list


print("\nGap Encoding")
print("-" * 65)

for word in sorted(postings):
    original = postings[word]
    encoded = gap_encode(original)
    decoded = gap_decode(encoded)

    print(f"Word: {word}")
    print(f"  Original: {original}")
    print(f"  Gaps:    {encoded}")
    print(f"  Decoded: {decoded}")


# --------------------------------------------------
# 6. SKIP POINTERS
# --------------------------------------------------

def build_skip_pointers(posting_list):
    """
    Create skip pointers at regular intervals.

    Example:
    [1, 2, 4, 5, 7, 8]
    skip pointer: index 0 -> index 2
    """

    if len(posting_list) < 3:
        return {}

    step = isqrt(len(posting_list))

    if step < 2:
        step = 2

    skips = {}

    for index in range(0, len(posting_list) - step, step):
        skips[index] = index + step

    return skips


def intersect_with_skips(left, right):
    """Intersect postings while using skip pointers when useful."""

    left_skips = build_skip_pointers(left)
    right_skips = build_skip_pointers(right)

    i = 0
    j = 0
    result = []
    comparisons = 0
    skips_used = 0

    while i < len(left) and j < len(right):
        comparisons += 1

        if left[i] == right[j]:
            result.append(left[i])
            i += 1
            j += 1

        elif left[i] < right[j]:
            if i in left_skips:
                next_i = left_skips[i]

                if left[next_i] <= right[j]:
                    i = next_i
                    skips_used += 1
                else:
                    i += 1
            else:
                i += 1

        else:
            if j in right_skips:
                next_j = right_skips[j]

                if right[next_j] <= left[i]:
                    j = next_j
                    skips_used += 1
                else:
                    j += 1
            else:
                j += 1

    return result, comparisons, skips_used


print("\nSkip Pointer Example")
print("-" * 65)

example_posting = [1, 2, 4, 5, 7, 8, 10, 12]

print("Posting list:", example_posting)
print("Skip pointers:", build_skip_pointers(example_posting))

skip_result, skip_comparisons, skips_used = intersect_with_skips(
    example_posting,
    [4, 5, 8, 12]
)

print("Intersection:", skip_result)
print("Comparisons:", skip_comparisons)
print("Skip jumps used:", skips_used)


# --------------------------------------------------
# 7. BASELINE LINEAR SCAN
# --------------------------------------------------

def baseline_scan(query):
    """Search every product directly."""

    words = set(tokenize(query))

    if not words:
        return [], 0

    result = []
    checks = 0

    for product in products:
        product_words = set(tokenize(product.name))
        checks += len(words)

        if words.issubset(product_words):
            result.append(product_to_doc_id[product.product_id])

    return result, checks


# --------------------------------------------------
# 8. COMPARE SEARCH METHODS
# --------------------------------------------------

print("\nBaseline Scan vs Inverted Index")
print("-" * 65)

queries = [
    "wireless",
    "headphones",
    "wireless headphones",
    "bluetooth speaker",
]

for query in queries:
    baseline_result, baseline_checks = baseline_scan(query)

    index_result, index_comparisons = search_and(query)

    print(f"\nQuery: {query}")
    print("Baseline result:", baseline_result)
    print("Index result:   ", index_result)
    print("Baseline checks:", baseline_checks)
    print("Index comparisons:", index_comparisons)
    print("Results match:", baseline_result == index_result)


# --------------------------------------------------
# 9. INDEX SIZE COMPARISON
# --------------------------------------------------

print("\nPosting List Storage Comparison")
print("-" * 65)

uncompressed_bytes = 0
compressed_bytes = 0

for word, posting_list in postings.items():
    gaps = gap_encode(posting_list)

    # Compare simple textual storage sizes.
    original_text = ",".join(map(str, posting_list))
    gap_text = ",".join(map(str, gaps))

    uncompressed_bytes += len(original_text.encode("utf-8"))
    compressed_bytes += len(gap_text.encode("utf-8"))

print("Uncompressed posting bytes:", uncompressed_bytes)
print("Gap-encoded posting bytes:", compressed_bytes)

if uncompressed_bytes > 0:
    reduction = (
        (uncompressed_bytes - compressed_bytes)
        / uncompressed_bytes
        * 100
    )

    print(f"Storage reduction: {reduction:.2f}%")


# --------------------------------------------------
# 10. DOCUMENT FREQUENCY
# --------------------------------------------------

print("\nDocument Frequency")
print("-" * 65)

for word in sorted(postings):
    document_frequency = len(postings[word])

    print(f"{word:15} -> {document_frequency}")


# --------------------------------------------------
# 11. INDEX BUILD TIME AND QUERY COST
# --------------------------------------------------

print("\nIndex Statistics")
print("-" * 65)

print(f"Index build time: {build_time:.8f} seconds")
print("Number of indexed terms:", len(postings))
print("Number of products:", len(products))


# --------------------------------------------------
# 12. FIXTURE TESTS
# --------------------------------------------------

print("\nFixture Tests")
print("-" * 65)

tests = [
    (
        "Posting lists are sorted",
        all(
            posting == sorted(posting)
            for posting in postings.values()
        ),
    ),
    (
        "AND query returns correct result",
        search_and("wireless headphones")[0] == [1],
    ),
    (
        "Gap encoding round trip",
        all(
            gap_decode(gap_encode(posting)) == posting
            for posting in postings.values()
        ),
    ),
    (
        "Skip intersection matches normal intersection",
        intersect_with_skips(
            [1, 2, 4, 5, 7, 8, 10, 12],
            [4, 5, 8, 12]
        )[0] == [4, 5, 8, 12],
    ),
    (
        "Baseline and index results match",
        all(
            baseline_scan(query)[0] == search_and(query)[0]
            for query in queries
        ),
    ),
    (
        "Unknown word returns empty result",
        search_and("unknownword") == ([], 0),
    ),
    (
        "Empty query returns empty result",
        search_and("") == ([], 0),
    ),
    (
        "Document frequency is correct",
        len(postings["wireless"]) == 2,
    ),
]

passed = 0

for test_name, success in tests:
    print(f"{test_name}: {success}")

    if success:
        passed += 1

print(f"\nTests passed: {passed}/{len(tests)}")

assert passed == len(tests)

print("\nOfficial Plan Session 31 implementation completed.")
