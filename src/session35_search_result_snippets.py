
"""
SESSION 35: SEARCH RESULT SNIPPETS

Generate short snippets from product descriptions
around matching query words.
"""

import re


products = [
    {
        "id": "P101",
        "name": "Wireless Headphones",
        "description": (
            "This wireless headphone has Bluetooth connectivity "
            "and a long battery life for music lovers."
        ),
    },
    {
        "id": "P102",
        "name": "Bluetooth Speaker",
        "description": (
            "A portable Bluetooth speaker with clear sound "
            "and powerful bass for outdoor use."
        ),
    },
    {
        "id": "P103",
        "name": "Gaming Mouse",
        "description": (
            "This gaming mouse provides accurate tracking "
            "and comfortable control during gameplay."
        ),
    },
]


def create_snippet(text, query, window=25):
    query_words = query.strip().split()

    if not query_words:
        return text[:window] + ("..." if len(text) > window else "")

    pattern = re.compile(
        r"(?<!\w)("
        + "|".join(re.escape(word) for word in query_words)
        + r")(?!\w)",
        re.IGNORECASE,
    )

    match = pattern.search(text)

    if not match:
        return text[:window] + ("..." if len(text) > window else "")

    start = max(0, match.start() - window)
    end = min(len(text), match.end() + window)

    snippet = text[start:end]

    if start > 0:
        snippet = "..." + snippet

    if end < len(text):
        snippet += "..."

    return pattern.sub(r"[\1]", snippet)


def main():
    print("=" * 65)
    print("SESSION 35: SEARCH RESULT SNIPPETS")
    print("=" * 65)

    query = "Bluetooth"

    print(f"\nSearch Query: {query}")
    print("\nSearch Snippets")
    print("-" * 65)

    for product in products:
        snippet = create_snippet(
            product["description"],
            query,
        )

        print(f"\nProduct: {product['name']}")
        print(f"Snippet: {snippet}")

    print("\nFixture Tests")
    print("-" * 65)

    sample = (
        "This wireless headphone has Bluetooth connectivity "
        "and a long battery life."
    )

    tests = [
        (
            "Matching query is highlighted",
            "[Bluetooth]" in create_snippet(sample, "Bluetooth"),
        ),
        (
            "Snippet contains matching word",
            "Bluetooth" in create_snippet(sample, "Bluetooth"),
        ),
        (
            "No match returns beginning of text",
            create_snippet("Hello world", "missing", 20)
            == "Hello world",
        ),
        (
            "Empty query returns text snippet",
            create_snippet("Hello world", "") == "Hello world",
        ),
        (
            "Short text remains unchanged",
            create_snippet("Short text", "Short") == "[Short] text",
        ),
        (
            "Long text snippet is shortened",
            len(create_snippet("A" * 200, "A", 10)) < 200,
        ),
        (
            "Special characters work",
            create_snippet("Learn C++ programming", "C++")
            == "Learn [C++] programming",
        ),
        (
            "Window value is accepted",
            "Bluetooth" in create_snippet(sample, "Bluetooth", 10),
        ),
    ]

    passed = 0

    for test_name, result in tests:
        print(f"{test_name}: {result}")

        if result:
            passed += 1

    print(f"\nTests passed: {passed}/{len(tests)}")

    if passed == len(tests):
        print("\nSession 35 completed successfully.")
    else:
        print("\nSome tests failed. Please check the code.")


if __name__ == "__main__":
    main()
