
from dataclasses import dataclass
import re


print("=" * 65)
print("SESSION 26: INVERTED INDEX FOR SEARCH OPTIMIZATION")
print("=" * 65)


# --------------------------------------------------
# 1. PRODUCT DATA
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


# --------------------------------------------------
# 2. TOKENIZATION
# --------------------------------------------------

def tokenize(text):
    """Convert text into lowercase words."""
    return re.findall(r"[a-z0-9]+", text.lower())


# --------------------------------------------------
# 3. BUILD INVERTED INDEX
# --------------------------------------------------

def build_inverted_index(products):
    inverted_index = {}

    for product in products:
        words = tokenize(product.name)

        for word in words:
            if word not in inverted_index:
                inverted_index[word] = set()

            inverted_index[word].add(product.product_id)

    return inverted_index


inverted_index = build_inverted_index(products)


# --------------------------------------------------
# 4. SEARCH USING INVERTED INDEX
# --------------------------------------------------

def search_products(query, mode="AND"):
    words = list(dict.fromkeys(tokenize(query)))

    if not words:
        return []

    # Get product IDs for every search word
    word_results = []

    for word in words:
        product_ids = inverted_index.get(word, set())

        if not product_ids:
            if mode.upper() == "AND":
                return []

        word_results.append(product_ids)

    if mode.upper() == "AND":
        # Products must contain every search word
        if not word_results:
            return []

        result_ids = set.intersection(*word_results)

    elif mode.upper() == "OR":
        # Products may contain any search word
        result_ids = set.union(*word_results)

    else:
        raise ValueError("Mode must be AND or OR")

    return sorted(result_ids)


# --------------------------------------------------
# 5. DISPLAY SEARCH RESULTS
# --------------------------------------------------

products_by_id = {
    product.product_id: product
    for product in products
}


def display_results(query, mode="AND"):
    result_ids = search_products(query, mode)

    print(f"\nQuery: {query}")
    print(f"Search mode: {mode}")
    print(f"Matching products: {len(result_ids)}")

    for product_id in result_ids:
        product = products_by_id[product_id]

        print(
            f"{product.product_id} | "
            f"{product.name} | "
            f"{product.category}"
        )


# --------------------------------------------------
# 6. DISPLAY INVERTED INDEX
# --------------------------------------------------

print("\nInverted Index")
print("-" * 65)

for word in sorted(inverted_index):
    product_ids = sorted(inverted_index[word])

    print(f"{word:15} -> {product_ids}")


# --------------------------------------------------
# 7. SEARCH EXAMPLES
# --------------------------------------------------

print("\nSearch Examples")
print("-" * 65)

display_results("wireless", mode="AND")
display_results("headphones", mode="AND")
display_results("wireless headphones", mode="AND")
display_results("wireless headphones", mode="OR")
display_results("unknown product", mode="AND")


# --------------------------------------------------
# 8. FIXTURE TESTS
# --------------------------------------------------

print("\nFixture Tests")
print("-" * 65)

tests = [
    (
        "Wireless search",
        search_products("wireless"),
        ["P101", "P108"],
    ),
    (
        "Headphones search",
        search_products("headphones"),
        ["P101", "P102"],
    ),
    (
        "AND search",
        search_products("wireless headphones", "AND"),
        ["P101"],
    ),
    (
        "OR search",
        search_products("wireless headphones", "OR"),
        ["P101", "P102", "P108"],
    ),
    (
        "Unknown search",
        search_products("unknown product"),
        [],
    ),
    (
        "Empty search",
        search_products(""),
        [],
    ),
]

passed = 0

for test_name, observed, expected in tests:
    success = observed == expected

    print(f"{test_name}: {success}")
    print(f"  Expected: {expected}")
    print(f"  Observed: {observed}")

    if success:
        passed += 1

print(f"\nTests passed: {passed}/{len(tests)}")

assert passed == len(tests)

print("\nSession 26 completed successfully.")
