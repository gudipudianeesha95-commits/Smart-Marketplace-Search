
print("=" * 65)
print("SESSION 31: SEARCH RESULT DEDUPLICATION")
print("=" * 65)


# --------------------------------------------------
# 1. PRODUCT DATA
# --------------------------------------------------

products = [
    {"id": "P101", "name": "Wireless Headphones", "price": 2500},
    {"id": "P102", "name": "Wired Headphones", "price": 800},
    {"id": "P103", "name": "Bluetooth Speaker", "price": 1800},
    {"id": "P104", "name": "Gaming Mouse", "price": 1200},
]


# --------------------------------------------------
# 2. DUPLICATE SEARCH RESULTS
# --------------------------------------------------

search_results = [
    products[0],
    products[1],
    products[0],
    products[2],
    products[1],
    products[3],
    products[0],
]

print("\nSearch Results Before Deduplication")
print("-" * 65)

for product in search_results:
    print(f"{product['id']} | {product['name']}")

print(f"\nTotal results before: {len(search_results)}")


# --------------------------------------------------
# 3. DEDUPLICATION FUNCTION
# --------------------------------------------------

def remove_duplicates(results):
    unique_products = []
    seen_ids = set()

    for product in results:
        product_id = product["id"]

        if product_id not in seen_ids:
            unique_products.append(product)
            seen_ids.add(product_id)

    return unique_products


# --------------------------------------------------
# 4. REMOVE DUPLICATES
# --------------------------------------------------

unique_results = remove_duplicates(search_results)

print("\nSearch Results After Deduplication")
print("-" * 65)

for product in unique_results:
    print(f"{product['id']} | {product['name']}")

print(f"\nTotal results after: {len(unique_results)}")


# --------------------------------------------------
# 5. FIXTURE TESTS
# --------------------------------------------------

print("\nFixture Tests")
print("-" * 65)

tests = [
    (
        "Duplicates removed",
        len(unique_results) == 4,
    ),
    (
        "Product IDs are unique",
        len({p["id"] for p in unique_results})
        == len(unique_results),
    ),
    (
        "Original order preserved",
        [p["id"] for p in unique_results]
        == ["P101", "P102", "P103", "P104"],
    ),
    (
        "First occurrence preserved",
        unique_results[0] is products[0],
    ),
    (
        "Empty results return empty",
        remove_duplicates([]) == [],
    ),
    (
        "No duplicates remain",
        remove_duplicates(unique_results) == unique_results,
    ),
    (
        "Single product remains",
        len(remove_duplicates([products[0]])) == 1,
    ),
    (
        "All unique products preserved",
        len(remove_duplicates(products)) == len(products),
    ),
]

passed = 0

for test_name, success in tests:
    print(f"{test_name}: {success}")

    if success:
        passed += 1

print(f"\nTests passed: {passed}/{len(tests)}")

assert passed == len(tests)

print("\nSession 31 completed successfully.")
