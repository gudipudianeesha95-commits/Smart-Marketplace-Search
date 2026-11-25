
print("=" * 65)
print("SESSION 29: PRODUCT SEARCH FILTERS")
print("=" * 65)


# --------------------------------------------------
# 1. PRODUCT DATA
# --------------------------------------------------

products = [
    {
        "id": "P101",
        "name": "Wireless Bluetooth Headphones",
        "category": "Audio",
        "price": 2500,
        "rating": 4.5,
    },
    {
        "id": "P102",
        "name": "Wired Headphones",
        "category": "Audio",
        "price": 800,
        "rating": 4.0,
    },
    {
        "id": "P103",
        "name": "Bluetooth Speaker",
        "category": "Audio",
        "price": 1800,
        "rating": 4.2,
    },
    {
        "id": "P104",
        "name": "Gaming Mouse",
        "category": "Electronics",
        "price": 1200,
        "rating": 4.3,
    },
    {
        "id": "P105",
        "name": "Laptop Backpack",
        "category": "Bags",
        "price": 1500,
        "rating": 3.9,
    },
    {
        "id": "P106",
        "name": "Smart Watch",
        "category": "Wearables",
        "price": 3500,
        "rating": 4.6,
    },
    {
        "id": "P107",
        "name": "USB Headset",
        "category": "Audio",
        "price": 1000,
        "rating": 3.8,
    },
    {
        "id": "P108",
        "name": "Wireless Earbuds",
        "category": "Audio",
        "price": 2200,
        "rating": 4.4,
    },
]


# --------------------------------------------------
# 2. SEARCH PRODUCTS
# --------------------------------------------------


def search_products(query):
    query_words = query.lower().split()

    # Fix: empty query should return no results
    if not query_words:
        return []

    results = []

    for product in products:
        product_words = product["name"].lower().split()

        if all(word in product_words for word in query_words):
            results.append(product)

    return results



# --------------------------------------------------
# 3. APPLY FILTERS
# --------------------------------------------------

def apply_filters(
    results,
    category=None,
    max_price=None,
    min_rating=None,
):
    filtered_results = []

    for product in results:

        # Category filter
        if category is not None:
            if product["category"].lower() != category.lower():
                continue

        # Maximum price filter
        if max_price is not None:
            if product["price"] > max_price:
                continue

        # Minimum rating filter
        if min_rating is not None:
            if product["rating"] < min_rating:
                continue

        filtered_results.append(product)

    return filtered_results


# --------------------------------------------------
# 4. DISPLAY RESULTS
# --------------------------------------------------

def display_results(results):
    if not results:
        print("No matching products found.")
        return

    for product in results:
        print(
            f"{product['id']} | "
            f"{product['name']} | "
            f"{product['category']} | "
            f"Rs. {product['price']} | "
            f"Rating: {product['rating']}"
        )


# --------------------------------------------------
# 5. SEARCH AND FILTER EXAMPLE
# --------------------------------------------------

query = "headphones"

print(f"\nSearch Query: {query}")

search_results = search_products(query)

print(f"Products before filtering: {len(search_results)}")

filtered_results = apply_filters(
    search_results,
    category="Audio",
    max_price=3000,
    min_rating=4.0,
)

print(f"Products after filtering: {len(filtered_results)}")

print("\nFiltered Results")
print("-" * 65)

display_results(filtered_results)


# --------------------------------------------------
# 6. FIXTURE TESTS
# --------------------------------------------------

print("\nFixture Tests")
print("-" * 65)

tests = [
    (
        "Category filter",
        all(p["category"] == "Audio"
            for p in apply_filters(search_results, category="Audio")),
    ),
    (
        "Maximum price filter",
        all(p["price"] <= 3000
            for p in apply_filters(search_results, max_price=3000)),
    ),
    (
        "Minimum rating filter",
        all(p["rating"] >= 4.0
            for p in apply_filters(search_results, min_rating=4.0)),
    ),
    (
        "Combined filters",
        len(filtered_results) == 2,
    ),
    (
        "Combined filter returns P101 and P102",
        [p["id"] for p in filtered_results] == ["P101", "P102"],
    ),
    (
        "No matching category returns empty",
        apply_filters(search_results, category="Furniture") == [],
    ),
    (
        "No filters preserve results",
        apply_filters(search_results) == search_results,
    ),
    (
        "Empty search returns empty",
        search_products("") == [],
    ),
]

passed = 0

for test_name, success in tests:
    print(f"{test_name}: {success}")

    if success:
        passed += 1

print(f"\nTests passed: {passed}/{len(tests)}")

assert passed == len(tests)

print("\nSession 29 completed successfully.")
