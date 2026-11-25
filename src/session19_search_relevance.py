
"""
SESSION 19: SEARCH RELEVANCE IMPROVEMENT

Improves Session 18 by:
1. Using a relevance threshold
2. Checking keyword coverage
3. Giving an exact phrase bonus
4. Filtering weak matches
5. Testing search quality
"""

import re
from dataclasses import dataclass


# ---------------------------------------------------------
# PRODUCT DATA
# ---------------------------------------------------------

@dataclass
class Product:
    product_id: str
    name: str
    description: str
    category: str
    price: float


PRODUCTS = [
    Product(
        "P101",
        "Wireless Bluetooth Headphones",
        "Noise cancelling headphones with clear sound",
        "Audio",
        2499,
    ),
    Product(
        "P102",
        "Wired Headphones",
        "Comfortable headphones with microphone",
        "Audio",
        799,
    ),
    Product(
        "P103",
        "Bluetooth Speaker",
        "Portable wireless speaker with powerful bass",
        "Audio",
        1999,
    ),
    Product(
        "P104",
        "Gaming Mouse",
        "Wireless mouse with adjustable sensitivity",
        "Electronics",
        1499,
    ),
    Product(
        "P105",
        "Laptop Backpack",
        "Water resistant bag for carrying a laptop",
        "Bags",
        1299,
    ),
    Product(
        "P106",
        "Smart Watch",
        "Fitness tracking watch with heart rate monitor",
        "Wearables",
        2999,
    ),
    Product(
        "P107",
        "USB Headset",
        "Headset with microphone for online meetings",
        "Audio",
        1599,
    ),
    Product(
        "P108",
        "Wireless Earbuds",
        "Bluetooth earbuds with charging case",
        "Audio",
        1899,
    ),
]


# ---------------------------------------------------------
# TEXT PROCESSING
# ---------------------------------------------------------

def tokenize(text: str) -> set[str]:
    """Convert text into lowercase words."""
    return set(re.findall(r"[a-z0-9]+", text.lower()))


# ---------------------------------------------------------
# RELEVANCE SCORING
# ---------------------------------------------------------

def calculate_relevance(
    product: Product,
    query: str,
) -> dict[str, float]:

    query_tokens = tokenize(query)
    name_tokens = tokenize(product.name)
    description_tokens = tokenize(product.description)

    if not query_tokens:
        return {
            "name_coverage": 0.0,
            "description_coverage": 0.0,
            "phrase_bonus": 0.0,
            "score": 0.0,
        }

    # How many query words appear in the product name?
    name_coverage = (
        len(query_tokens & name_tokens) / len(query_tokens)
    )

    # How many query words appear in the description?
    description_coverage = (
        len(query_tokens & description_tokens)
        / len(query_tokens)
    )

    # Exact phrase bonus
    normalized_query = " ".join(query.lower().split())
    normalized_name = " ".join(product.name.lower().split())

    phrase_bonus = (
        0.20
        if normalized_query in normalized_name
        else 0.0
    )

    # Weighted relevance score
    score = (
        0.70 * name_coverage
        + 0.30 * description_coverage
        + phrase_bonus
    )

    # Keep score within 0 and 1
    score = min(score, 1.0)

    return {
        "name_coverage": name_coverage,
        "description_coverage": description_coverage,
        "phrase_bonus": phrase_bonus,
        "score": score,
    }


# ---------------------------------------------------------
# RELEVANCE FILTER
# ---------------------------------------------------------

def is_relevant(
    product: Product,
    query: str,
    threshold: float = 0.35,
) -> bool:

    query_tokens = tokenize(query)

    if not query_tokens:
        return False

    details = calculate_relevance(product, query)

    name_coverage = details["name_coverage"]
    description_coverage = details["description_coverage"]
    score = details["score"]

    # Require a meaningful match:
    # - At least half of the query words in the name, OR
    # - At least 75% of the query words in the description
    meaningful_match = (
        name_coverage >= 0.50
        or description_coverage >= 0.75
    )

    return score >= threshold and meaningful_match


# ---------------------------------------------------------
# IMPROVED SEARCH
# ---------------------------------------------------------

def improved_search(
    products: list[Product],
    query: str,
    threshold: float = 0.35,
) -> list[dict]:

    if not tokenize(query):
        return []

    results = []

    for product in products:

        if not is_relevant(product, query, threshold):
            continue

        details = calculate_relevance(product, query)

        results.append({
            "product": product,
            "score": details["score"],
            "details": details,
        })

    # Sort by score, then lower price
    results.sort(
        key=lambda item: (
            -item["score"],
            item["product"].price,
        )
    )

    return results


# ---------------------------------------------------------
# TESTS
# ---------------------------------------------------------

def run_tests():

    print("\n" + "=" * 65)
    print("SESSION 19: RELEVANCE TESTS")
    print("=" * 65)

    # Test 1: Relevant query
    results = improved_search(
        PRODUCTS,
        "wireless headphones",
    )

    result_ids = [
        item["product"].product_id
        for item in results
    ]

    print("\nTest 1: Relevant products")
    print(f"Result IDs: {result_ids}")

    assert "P101" in result_ids
    assert "P102" in result_ids
    assert "P104" not in result_ids

    print("Passed: unrelated Gaming Mouse filtered")

    # Test 2: Exact phrase should rank first
    print("\nTest 2: Exact phrase ranking")

    assert results[0]["product"].product_id == "P101"

    print("Passed: P101 ranked first")

    # Test 3: Empty query
    print("\nTest 3: Empty query")

    empty_results = improved_search(PRODUCTS, "")

    assert empty_results == []

    print("Passed: empty query returns no results")

    # Test 4: No matching product
    print("\nTest 4: Unknown product query")

    unknown_results = improved_search(
        PRODUCTS,
        "quantum telescope",
    )

    assert unknown_results == []

    print("Passed: unrelated query returns no results")

    # Test 5: Scores are valid
    print("\nTest 5: Score validation")

    assert all(
        0.0 <= item["score"] <= 1.0
        for item in results
    )

    print("Passed: all scores are between 0 and 1")

    # Test 6: Results sorted
    print("\nTest 6: Sorting validation")

    assert all(
        results[i]["score"] >= results[i + 1]["score"]
        for i in range(len(results) - 1)
    )

    print("Passed: results are sorted correctly")

    print("\nAll Session 19 tests passed.")


# ---------------------------------------------------------
# MAIN
# ---------------------------------------------------------

def main():

    print("=" * 65)
    print("SESSION 19: SEARCH RELEVANCE IMPROVEMENT")
    print("=" * 65)

    query = "wireless headphones"

    print(f"\nSearch query: {query}")
    print("Relevance threshold: 0.35")

    results = improved_search(
        PRODUCTS,
        query,
        threshold=0.35,
    )

    print("\nImproved Search Results")
    print("-" * 65)

    for rank, item in enumerate(results, start=1):

        product = item["product"]
        details = item["details"]

        print(f"\nRank: {rank}")
        print(f"Product ID: {product.product_id}")
        print(f"Name: {product.name}")
        print(f"Price: Rs. {product.price:.2f}")
        print(f"Relevance Score: {item['score']:.3f}")

        print(
            f"Name Coverage: "
            f"{details['name_coverage']:.2f}"
        )

        print(
            f"Description Coverage: "
            f"{details['description_coverage']:.2f}"
        )

        print(
            f"Exact Phrase Bonus: "
            f"{details['phrase_bonus']:.2f}"
        )

    print(f"\nTotal relevant products: {len(results)}")

    run_tests()

    print("\nSession 19 completed.")


if __name__ == "__main__":
    main()
