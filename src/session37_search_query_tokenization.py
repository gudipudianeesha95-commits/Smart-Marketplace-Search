
"""
SESSION 37: SEARCH QUERY TOKENIZATION

Convert a search query into individual tokens.
"""


def normalize_query(query):
    if not isinstance(query, str):
        raise TypeError("Query must be a string")

    return " ".join(query.split()).lower()


def tokenize_query(query):
    normalized = normalize_query(query)

    if not normalized:
        return []

    return normalized.split()


def main():
    print("=" * 65)
    print("SESSION 37: SEARCH QUERY TOKENIZATION")
    print("=" * 65)

    sample_queries = [
        "Wireless Headphones",
        "  Bluetooth   Speaker  ",
        "Gaming Mouse under 3000",
        "",
    ]

    print("\nTokenized Queries")
    print("-" * 65)

    for query in sample_queries:
        print(f"Original: {repr(query)}")
        print(f"Tokens:   {tokenize_query(query)}")
        print()

    print("Fixture Tests")
    print("-" * 65)

    tests = [
        (
            "Splits words correctly",
            tokenize_query("wireless headphones")
            == ["wireless", "headphones"],
        ),
        (
            "Converts tokens to lowercase",
            tokenize_query("WIRELESS Mouse")
            == ["wireless", "mouse"],
        ),
        (
            "Removes extra spaces",
            tokenize_query("  wireless   mouse  ")
            == ["wireless", "mouse"],
        ),
        (
            "Handles empty query",
            tokenize_query("") == [],
        ),
        (
            "Handles spaces-only query",
            tokenize_query("     ") == [],
        ),
        (
            "Preserves numeric tokens",
            tokenize_query("headphones under 3000")
            == ["headphones", "under", "3000"],
        ),
        (
            "Handles tabs and newlines",
            tokenize_query("wireless\t\nheadphones")
            == ["wireless", "headphones"],
        ),
        (
            "Rejects non-string input",
            False,
        ),
    ]

    try:
        tokenize_query(123)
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
        print("\nSession 37 completed successfully.")
    else:
        print("\nSome tests failed. Please check the code.")


if __name__ == "__main__":
    main()
