
"""
SESSION 20: SEARCH AUTOCOMPLETE USING TRIE

Searches prefixes from any word in a product name.
Returns complete product names with original capitalization.
"""

from dataclasses import dataclass, field


@dataclass
class TrieNode:
    children: dict[str, "TrieNode"] = field(default_factory=dict)
    suggestions: list[str] = field(default_factory=list)


class Trie:

    def __init__(self):
        self.root = TrieNode()

    def insert_word(self, word: str, product_name: str) -> None:
        node = self.root

        for char in word.lower():
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

            if product_name not in node.suggestions:
                node.suggestions.append(product_name)

    def insert_product(self, product_name: str) -> None:
        words = product_name.split()

        for word in words:
            self.insert_word(word, product_name)

    def search_prefix(self, prefix: str) -> list[str]:
        prefix = prefix.lower().strip()

        if not prefix:
            return []

        node = self.root

        for char in prefix:
            if char not in node.children:
                return []

            node = node.children[char]

        return sorted(node.suggestions)


PRODUCT_NAMES = [
    "Wireless Bluetooth Headphones",
    "Wired Headphones",
    "Bluetooth Speaker",
    "Gaming Mouse",
    "Laptop Backpack",
    "Smart Watch",
    "USB Headset",
    "Wireless Earbuds",
]


def build_autocomplete_index(product_names: list[str]) -> Trie:
    trie = Trie()

    for product_name in product_names:
        trie.insert_product(product_name)

    return trie


def autocomplete(
    trie: Trie,
    prefix: str,
    limit: int = 5,
) -> list[str]:

    if limit <= 0:
        return []

    return trie.search_prefix(prefix)[:limit]


def main():

    print("=" * 65)
    print("SESSION 20: SEARCH AUTOCOMPLETE USING TRIE")
    print("=" * 65)

    trie = build_autocomplete_index(PRODUCT_NAMES)

    for prefix in ["wire", "head", "blue", "lap", "xyz"]:

        print(f"\nPrefix: {prefix}")

        suggestions = autocomplete(trie, prefix)

        if suggestions:
            for suggestion in suggestions:
                print(f"Suggestion: {suggestion}")
        else:
            print("No suggestions found")

    print("\n" + "=" * 65)
    print("SESSION 20: AUTOCOMPLETE TESTS")
    print("=" * 65)

    wire_results = autocomplete(trie, "wire")

    print("\nTest 1: Prefix wire")
    print(f"Observed: {wire_results}")
    print("Passed:", len(wire_results) == 3)

    head_results = autocomplete(trie, "head")

    print("\nTest 2: Prefix head")
    print(f"Observed: {head_results}")
    print("Passed:", len(head_results) == 3)

    blue_results = autocomplete(trie, "blue")

    print("\nTest 3: Prefix blue")
    print(f"Observed: {blue_results}")
    print("Passed:", blue_results == ["Bluetooth Speaker"])

    unknown_results = autocomplete(trie, "xyz")

    print("\nTest 4: Unknown prefix")
    print(f"Observed: {unknown_results}")
    print("Passed:", unknown_results == [])

    empty_results = autocomplete(trie, "")

    print("\nTest 5: Empty prefix")
    print(f"Observed: {empty_results}")
    print("Passed:", empty_results == [])

    limited_results = autocomplete(trie, "wire", limit=1)

    print("\nTest 6: Suggestion limit")
    print(f"Observed: {limited_results}")
    print("Passed:", len(limited_results) == 1)

    print("\nAll Session 20 tests completed.")


if __name__ == "__main__":
    main()
