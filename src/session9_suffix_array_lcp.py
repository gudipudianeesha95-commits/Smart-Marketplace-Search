
"""
Session 9: Suffix Arrays and LCP

Project: Smart Marketplace Search and Real Time Analytics System
"""

from pathlib import Path
import csv
import time


# ---------------------------------------------------------
# 1. Project paths
# ---------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

FIXTURE_PATH = PROJECT_ROOT / "data" / "session9_text_fixture.txt"
PRODUCTS_PATH = PROJECT_ROOT / "data" / "products.csv"


# ---------------------------------------------------------
# 2. Read the small learning fixture
# ---------------------------------------------------------

def read_documents():
    """Read the small fixture used for suffix-array learning."""
    with open(FIXTURE_PATH, "r", encoding="utf-8") as file:
        documents = [
            line.strip()
            for line in file
            if line.strip()
        ]

    return documents


# ---------------------------------------------------------
# 3. Combine documents with a separator
# ---------------------------------------------------------

def combine_documents(documents):
    """Combine documents using # as a document separator."""
    return "#".join(documents) + "#"


# ---------------------------------------------------------
# 4. Construct suffix array
# ---------------------------------------------------------

def build_suffix_array(text):
    """
    Construct a suffix array using Python sorting.

    This is a simple baseline, not DC3.
    """
    suffixes = [
        (text[index:], index)
        for index in range(len(text))
    ]

    suffixes.sort()

    return [
        position
        for suffix, position in suffixes
    ]


# ---------------------------------------------------------
# 5. LCP functions
# ---------------------------------------------------------

def lcp_length(first, second):
    """Calculate the longest common prefix length."""
    length = 0

    while (
        length < len(first)
        and length < len(second)
        and first[length] == second[length]
    ):
        length += 1

    return length


def build_lcp_array(text, suffix_array):
    """Build the LCP array for adjacent sorted suffixes."""
    if not suffix_array:
        return []

    lcp_array = [0]

    for index in range(1, len(suffix_array)):
        previous_position = suffix_array[index - 1]
        current_position = suffix_array[index]

        previous_suffix = text[previous_position:]
        current_suffix = text[current_position:]

        common_length = lcp_length(
            previous_suffix,
            current_suffix
        )

        lcp_array.append(common_length)

    return lcp_array


# ---------------------------------------------------------
# 6. Direct search for the small fixture
# ---------------------------------------------------------

def direct_search(text, pattern):
    """Find all matches using direct scanning."""
    if not pattern or "#" in pattern:
        return []

    matches = []

    for index in range(len(text) - len(pattern) + 1):
        if text[index:index + len(pattern)] == pattern:
            matches.append(index)

    return matches


# ---------------------------------------------------------
# 7. Suffix-array substring search
# ---------------------------------------------------------

def suffix_array_search(text, suffix_array, pattern):
    """Find matching positions using binary search."""
    if not pattern or "#" in pattern:
        return []

    left = 0
    right = len(suffix_array)
    pattern_length = len(pattern)

    # Find the first suffix that is >= pattern.
    while left < right:
        middle = (left + right) // 2
        position = suffix_array[middle]

        suffix_prefix = text[
            position:position + pattern_length
        ]

        if suffix_prefix < pattern:
            left = middle + 1
        else:
            right = middle

    matches = []
    index = left

    # Collect suffixes that begin with the pattern.
    while index < len(suffix_array):
        position = suffix_array[index]

        suffix_prefix = text[
            position:position + pattern_length
        ]

        if suffix_prefix == pattern:
            matches.append(position)
            index += 1
        else:
            break

    return sorted(matches)


# ---------------------------------------------------------
# 8. Read actual marketplace products
# ---------------------------------------------------------

def read_products():
    """Read product records from products.csv."""
    with open(
        PRODUCTS_PATH,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:
        reader = csv.DictReader(file)
        products = list(reader)

    return products


# ---------------------------------------------------------
# 9. Build a searchable product-description index
# ---------------------------------------------------------

def build_product_text(products):
    """
    Combine descriptions into one searchable text.

    Save each description's start and end position.
    These boundaries help prevent cross-product matches.
    """
    parts = []
    document_ranges = []

    current_position = 0

    for product in products:
        description = product["description"].strip()

        start_position = current_position
        end_position = start_position + len(description)

        parts.append(description)

        document_ranges.append({
            "product_id": product["product_id"],
            "title": product["title"],
            "start": start_position,
            "end": end_position,
        })

        current_position = end_position

        # Add separator between descriptions.
        parts.append("#")
        current_position += 1

    searchable_text = "".join(parts)

    return searchable_text, document_ranges


# ---------------------------------------------------------
# 10. Search product descriptions directly
# ---------------------------------------------------------

def direct_product_search(products, pattern):
    """Search each product description independently."""
    if not pattern:
        return []

    matching_products = []

    for product in products:
        description = product["description"]

        if pattern.lower() in description.lower():
            matching_products.append(product["product_id"])

    return matching_products


# ---------------------------------------------------------
# 11. Search product descriptions using suffix array
# ---------------------------------------------------------

def suffix_product_search(
    searchable_text,
    suffix_array,
    document_ranges,
    pattern
):
    """
    Search the combined text using the suffix array.

    A match is accepted only if it lies completely inside
    one product description.
    """
    if not pattern or "#" in pattern:
        return []

    # Search case-insensitively.
    pattern = pattern.lower()
    searchable_lower = searchable_text.lower()

    positions = suffix_array_search(
        searchable_lower,
        suffix_array,
        pattern
    )

    matching_product_ids = []

    for position in positions:
        match_end = position + len(pattern)

        for document in document_ranges:
            if (
                position >= document["start"]
                and match_end <= document["end"]
            ):
                matching_product_ids.append(
                    document["product_id"]
                )
                break

    return matching_product_ids


# ---------------------------------------------------------
# 12. Run the small fixture tests
# ---------------------------------------------------------

def run_fixture_tests():
    documents = read_documents()
    text = combine_documents(documents)

    suffix_array = build_suffix_array(text)
    lcp_array = build_lcp_array(text, suffix_array)

    print("=" * 60)
    print("SESSION 9: SUFFIX ARRAY AND LCP")
    print("=" * 60)

    print("\nInput documents:")
    for index, document in enumerate(documents, start=1):
        print(f"Document {index}: {document}")

    print("\nCombined text:")
    print(text)

    print("\nSuffix Array:")
    print(suffix_array)

    print("\nLCP Array:")
    print(lcp_array)

    print("\nFixture substring tests:")

    test_patterns = [
        "ana",
        "band",
        "xyz",
        "a#b",
    ]

    for pattern in test_patterns:
        direct_result = direct_search(text, pattern)

        suffix_result = suffix_array_search(
            text,
            suffix_array,
            pattern
        )

        print(f"\nPattern: {pattern}")
        print(f"Direct search: {direct_result}")
        print(f"Suffix array search: {suffix_result}")
        print(f"Correctness: {direct_result == suffix_result}")


# ---------------------------------------------------------
# 13. Run real marketplace product tests
# ---------------------------------------------------------

def run_marketplace_tests():
    products = read_products()

    searchable_text, document_ranges = build_product_text(
        products
    )

    print("\n" + "=" * 60)
    print("REAL MARKETPLACE PRODUCT SEARCH")
    print("=" * 60)

    print(f"\nProducts loaded: {len(products)}")
    print(f"Combined description length: {len(searchable_text)}")

    # Build the suffix array.
    start_time = time.perf_counter()

    suffix_array = build_suffix_array(
        searchable_text.lower()
    )

    construction_time = time.perf_counter() - start_time

    print(
        "Suffix array construction time: "
        f"{construction_time:.8f} seconds"
    )

    # Search terms chosen from your product descriptions.
    test_patterns = [
        "laptop",
        "programming",
        "coding",
        "xyz",
    ]

    for pattern in test_patterns:
        direct_result = direct_product_search(
            products,
            pattern
        )

        suffix_result = suffix_product_search(
            searchable_text,
            suffix_array,
            document_ranges,
            pattern
        )

        print(f"\nSearch query: {pattern}")
        print(f"Direct search product IDs: {direct_result}")
        print(f"Suffix-array product IDs: {suffix_result}")
        print(
            "Correctness: "
            f"{sorted(direct_result) == sorted(suffix_result)}"
        )

        print("Matching products:")

        for product in products:
            if product["product_id"] in suffix_result:
                print(
                    f'{product["product_id"]} - '
                    f'{product["title"]}'
                )


# ---------------------------------------------------------
# 14. Main program
# ---------------------------------------------------------

def main():
    run_fixture_tests()
    run_marketplace_tests()


if __name__ == "__main__":
    main()
