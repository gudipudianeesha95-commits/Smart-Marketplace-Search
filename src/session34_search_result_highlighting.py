
"""
SESSION 34: SEARCH RESULT HIGHLIGHTING

Highlight query words in product names and descriptions.
"""

import re


products = [
    {
        "id": "P101",
        "name": "Wireless Headphones",
        "description": "Bluetooth wireless headphones",
    },
    {
        "id": "P102",
        "name": "Bluetooth Speaker",
        "description": "Portable wireless speaker",
    },
    {
        "id": "P103",
        "name": "Gaming Mouse",
        "description": "USB gaming mouse",
    },
]


def highlight_text(text, query):
    query_words = query.strip().split()

    if not query_words:
        return text

    # Escape special characters and match complete words.
    pattern = re.compile(
        r"(?<!\w)("
        + "|".join(re.escape(word) for word in query_words)
        + r")(?!\w)",
        re.IGNORECASE,
    )

    return pattern.sub(r"[\1]", text)


def highlight_product(product, query):
    return {
        "id": product["id"],
        "name": highlight_text(product["name"], query),
        "description": highlight_text(product["description"], query),
    }


def main():
    print("=" * 65)
    print("SESSION 34: SEARCH RESULT HIGHLIGHTING")
    print("=" * 65)

    query = "wireless headphones"

    print(f"\nSearch Query: {query}")
    print("\nHighlighted Search Results")
    print("-" * 65)

    for product in products:
        highlighted = highlight_product(product, query)

        print(f"\nProduct ID: {highlighted['id']}")
        print(f"Name: {highlighted['name']}")
        print(f"Description: {highlighted['description']}")

    print("\nFixture Tests")
    print("-" * 65)

    tests = [
        (
            "Matching word is highlighted",
            highlight_text("Wireless headphones", "wireless")
            == "[Wireless] headphones",
        ),
        (
            "Matching is case-insensitive",
            highlight_text("WIRELESS", "wireless")
            == "[WIRELESS]",
        ),
        (
            "Multiple query words are highlighted",
            highlight_text("Wireless headphones", "wireless headphones")
            == "[Wireless] [headphones]",
        ),
        (
            "Non-matching word remains unchanged",
            highlight_text("Bluetooth speaker", "wireless")
            == "Bluetooth speaker",
        ),
        (
            "Empty query returns original text",
            highlight_text("Wireless headphones", "")
            == "Wireless headphones",
        ),
        (
            "Partial word is not highlighted",
            highlight_text("Headphone stand", "phone")
            == "Headphone stand",
        ),
        (
            "Special characters are treated literally",
            highlight_text("C++ programming", "C++")
            == "[C++] programming",
        ),
        (
            "Product highlighting preserves ID",
            highlight_product(products[0], "wireless")["id"]
            == "P101",
        ),
    ]

    passed = 0

    for test_name, result in tests:
        print(f"{test_name}: {result}")

        if result:
            passed += 1

    print(f"\nTests passed: {passed}/{len(tests)}")

    if passed == len(tests):
        print("\nSession 34 completed successfully.")
    else:
        print("\nSome tests failed. Please check the code.")


if __name__ == "__main__":
    main()
