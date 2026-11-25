
"""
SESSION 32: SEARCH RESULT GROUPING

Group marketplace search results by category.
"""

from collections import defaultdict


products = [
    {"id": "P101", "name": "Wireless Headphones", "category": "Audio", "price": 2500},
    {"id": "P102", "name": "Bluetooth Speaker", "category": "Audio", "price": 1800},
    {"id": "P103", "name": "Gaming Mouse", "category": "Electronics", "price": 1200},
    {"id": "P104", "name": "Laptop Stand", "category": "Accessories", "price": 900},
    {"id": "P105", "name": "USB Keyboard", "category": "Electronics", "price": 1500},
    {"id": "P106", "name": "Phone Case", "category": "Accessories", "price": 500},
]


def group_by_category(results):
    grouped = defaultdict(list)

    for product in results:
        category = product["category"]
        grouped[category].append(product)

    return dict(grouped)


def main():
    print("=" * 65)
    print("SESSION 32: SEARCH RESULT GROUPING")
    print("=" * 65)

    grouped_results = group_by_category(products)

    print("\nGrouped Search Results")
    print("-" * 65)

    for category, items in grouped_results.items():
        print(f"\nCategory: {category}")
        for product in items:
            print(
                f"  {product['id']} - {product['name']} "
                f"- Rs. {product['price']}"
            )

    print("\nFixture Tests")
    print("-" * 65)

    tests = [
        (
            "Audio contains 2 products",
            len(grouped_results["Audio"]) == 2,
        ),
        (
            "Electronics contains 2 products",
            len(grouped_results["Electronics"]) == 2,
        ),
        (
            "Accessories contains 2 products",
            len(grouped_results["Accessories"]) == 2,
        ),
        (
            "All products are grouped",
            sum(len(items) for items in grouped_results.values())
            == len(products),
        ),
        (
            "Original product order is preserved",
            grouped_results["Audio"][0]["id"] == "P101"
            and grouped_results["Audio"][1]["id"] == "P102",
        ),
        (
            "Empty input returns empty dictionary",
            group_by_category([]) == {},
        ),
        (
            "Single product groups correctly",
            len(
                group_by_category([products[0]])["Audio"]
            ) == 1,
        ),
        (
            "No product is lost",
            {
                product["id"]
                for items in grouped_results.values()
                for product in items
            }
            == {product["id"] for product in products},
        ),
    ]

    passed = 0

    for test_name, result in tests:
        print(f"{test_name}: {result}")
        if result:
            passed += 1

    print(f"\nTests passed: {passed}/{len(tests)}")

    if passed == len(tests):
        print("\nSession 32 completed successfully.")
    else:
        print("\nSome tests failed. Please check the code.")


if __name__ == "__main__":
    main()
