
"""
SESSION 33: SEARCH RESULT FACETING

Calculate category counts and price ranges
for marketplace search results.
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


def calculate_facets(results):
    facets = defaultdict(list)

    for product in results:
        facets[product["category"]].append(product["price"])

    summary = {}

    for category, prices in facets.items():
        summary[category] = {
            "count": len(prices),
            "min_price": min(prices),
            "max_price": max(prices),
        }

    return summary


def main():
    print("=" * 65)
    print("SESSION 33: SEARCH RESULT FACETING")
    print("=" * 65)

    summary = calculate_facets(products)

    print("\nCategory Facets")
    print("-" * 65)

    for category, details in summary.items():
        print(f"\nCategory: {category}")
        print(f"Product count: {details['count']}")
        print(f"Minimum price: Rs. {details['min_price']}")
        print(f"Maximum price: Rs. {details['max_price']}")

    total_products = sum(
        details["count"] for details in summary.values()
    )

    print(f"\nTotal products: {total_products}")

    print("\nFixture Tests")
    print("-" * 65)

    tests = [
        (
            "Audio count is 2",
            summary["Audio"]["count"] == 2,
        ),
        (
            "Electronics count is 2",
            summary["Electronics"]["count"] == 2,
        ),
        (
            "Accessories count is 2",
            summary["Accessories"]["count"] == 2,
        ),
        (
            "Audio minimum price is 1800",
            summary["Audio"]["min_price"] == 1800,
        ),
        (
            "Audio maximum price is 2500",
            summary["Audio"]["max_price"] == 2500,
        ),
        (
            "Total product count is 6",
            total_products == 6,
        ),
        (
            "Empty input returns empty dictionary",
            calculate_facets([]) == {},
        ),
        (
            "Single product facet is correct",
            calculate_facets([products[0]])["Audio"]
            == {
                "count": 1,
                "min_price": 2500,
                "max_price": 2500,
            },
        ),
    ]

    passed = 0

    for test_name, result in tests:
        print(f"{test_name}: {result}")
        if result:
            passed += 1

    print(f"\nTests passed: {passed}/{len(tests)}")

    if passed == len(tests):
        print("\nSession 33 completed successfully.")
    else:
        print("\nSome tests failed. Please check the code.")


if __name__ == "__main__":
    main()
