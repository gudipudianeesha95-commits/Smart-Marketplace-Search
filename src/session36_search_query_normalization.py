
"""
SESSION 36: SEARCH QUERY NORMALIZATION

Clean search queries before processing them.
"""


def normalize_query(query):
    if not isinstance(query, str):
        raise TypeError("Query must be a string")

    # Remove extra spaces and convert to lowercase.
    normalized = " ".join(query.split())

    return normalized.lower()


def main():
    print("=" * 65)
    print("SESSION 36: SEARCH QUERY NORMALIZATION")
    print("=" * 65)

    sample_queries = [
        "  WIRELESS   Headphones  ",
        "Bluetooth Speaker",
        "   Gaming    Mouse   ",
        "",
    ]

    print("\nNormalized Queries")
    print("-" * 65)

    for query in sample_queries:
        print(f"Original:   {repr(query)}")
        print(f"Normalized: {repr(normalize_query(query))}")
        print()

    print("Fixture Tests")
    print("-" * 65)

    tests = [
        (
            "Converts uppercase to lowercase",
            normalize_query("WIRELESS") == "wireless",
        ),
        (
            "Removes leading and trailing spaces",
            normalize_query("  mouse  ") == "mouse",
        ),
        (
            "Reduces multiple spaces",
            normalize_query("wireless   headphones")
            == "wireless headphones",
        ),
        (
            "Handles tabs and newlines",
            normalize_query("wireless\t\nheadphones")
            == "wireless headphones",
        ),
        (
            "Empty query remains empty",
            normalize_query("") == "",
        ),
        (
            "Spaces-only query becomes empty",
            normalize_query("     ") == "",
        ),
        (
            "Preserves numbers",
            normalize_query("  USB 3.0  ") == "usb 3.0",
        ),
        (
            "Rejects non-string input",
            False,
        ),
    ]

    # Test non-string input separately.
    try:
        normalize_query(123)
    except TypeError:
        tests[-1] = (
            "Rejects non-string input",
            True,
        )

    passed = 0

    for test_name, result in tests:
        print(f"{test_name}: {result}")

        if result:
            passed += 1

    print(f"\nTests passed: {passed}/{len(tests)}")

    if passed == len(tests):
        print("\nSession 36 completed successfully.")
    else:
        print("\nSome tests failed. Please check the code.")


if __name__ == "__main__":
    main()
