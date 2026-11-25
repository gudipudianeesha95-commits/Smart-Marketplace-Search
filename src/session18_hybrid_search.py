
"""
SESSION 18: HYBRID PRODUCT SEARCH RANKING

Combines:
1. Product-name keyword matching
2. Description keyword matching
3. Category matching
4. Price preference

No external libraries required.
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
# SEARCH SCORING
# ---------------------------------------------------------

def calculate_score(
    product: Product,
    query_tokens: set[str],
    preferred_category: str | None = None,
    max_price: float | None = None,
) -> tuple[float, dict[str, float]]:

    name_tokens = tokenize(product.name)
    description_tokens = tokenize(product.description)

    # 1. Name relevance
    name_match = (
        len(query_tokens & name_tokens) / len(query_tokens)
        if query_tokens else 0.0
    )

    # 2. Description relevance
    description_match = (
        len(query_tokens & description_tokens) / len(query_tokens)
        if query_tokens else 0.0
    )

    # 3. Category relevance
    category_match = 0.0

    if preferred_category:
        if product.category.lower() == preferred_category.lower():
            category_match = 1.0

    # 4. Price preference
    price_match = 0.0

    if max_price is not None and max_price > 0:
        if product.price <= max_price:
            price_match = 1.0

    # Weighted hybrid score
    final_score = (
        0.60 * name_match
        + 0.25 * description_match
        + 0.10 * category_match
        + 0.05 * price_match
    )

    components = {
        "name": name_match,
        "description": description_match,
        "category": category_match,
        "price": price_match,
    }

    return final_score, components


# ---------------------------------------------------------
# HYBRID SEARCH
# ---------------------------------------------------------

def hybrid_search(
    products: list[Product],
    query: str,
    preferred_category: str | None = None,
    max_price: float | None = None,
) -> list[dict]:

    query_tokens = tokenize(query)

    if not query_tokens:
        return []

    results = []

    for product in products:

        score, components = calculate_score(
            product,
            query_tokens,
            preferred_category,
            max_price,
        )

        # Ignore products with no keyword match
        keyword_match = (
            components["name"] > 0
            or components["description"] > 0
        )

        if not keyword_match:
            continue

        results.append({
            "product": product,
            "score": score,
            "components": components,
        })

    # Highest score first
    results.sort(
        key=lambda item: (
            -item["score"],
            item["product"].price,
            item["product"].product_id,
        )
    )

    return results


# ---------------------------------------------------------
# TESTING AND DEMONSTRATION
# ---------------------------------------------------------

def main():

    print("=" * 65)
    print("SESSION 18: HYBRID PRODUCT SEARCH RANKING")
    print("=" * 65)

    query = "wireless headphones"
    preferred_category = "Audio"
    max_price = 3000

    print("\nSearch Configuration")
    print("-" * 65)
    print(f"Query: {query}")
    print(f"Preferred category: {preferred_category}")
    print(f"Maximum preferred price: Rs. {max_price}")

    results = hybrid_search(
        PRODUCTS,
        query,
        preferred_category,
        max_price,
    )

    print("\nRanked Search Results")
    print("-" * 65)

    for rank, item in enumerate(results, start=1):

        product = item["product"]
        components = item["components"]

        print(f"\nRank: {rank}")
        print(f"Product ID: {product.product_id}")
        print(f"Name: {product.name}")
        print(f"Category: {product.category}")
        print(f"Price: Rs. {product.price:.2f}")
        print(f"Final Score: {item['score']:.3f}")

        print(
            "Score Components: "
            f"Name={components['name']:.2f}, "
            f"Description={components['description']:.2f}, "
            f"Category={components['category']:.2f}, "
            f"Price={components['price']:.2f}"
        )

    # -----------------------------------------------------
    # VERIFICATION
    # -----------------------------------------------------

    print("\n" + "=" * 65)
    print("SESSION 18: VERIFICATION")
    print("=" * 65)

    expected_first = "P101"

    observed_first = (
        results[0]["product"].product_id
        if results else None
    )

    print(f"Expected first product: {expected_first}")
    print(f"Observed first product: {observed_first}")
    print(f"Correct: {expected_first == observed_first}")

    all_scores_valid = all(
        0.0 <= item["score"] <= 1.0
        for item in results
    )

    print(f"All scores between 0 and 1: {all_scores_valid}")

    results_sorted = all(
        results[i]["score"] >= results[i + 1]["score"]
        for i in range(len(results) - 1)
    )

    print(f"Results sorted by score: {results_sorted}")

    print(f"Total matching products: {len(results)}")

    print("\nSession 18 completed.")


if __name__ == "__main__":
    main()
