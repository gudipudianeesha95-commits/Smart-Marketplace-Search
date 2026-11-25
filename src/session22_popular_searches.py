
"""
SESSION 22: POPULAR SEARCHES

Ranks search suggestions using query frequency.
"""

from collections import Counter


# ---------------------------------------------------------
# SAMPLE SEARCH HISTORY
# ---------------------------------------------------------

SEARCH_HISTORY = [
    "wireless headphones",
    "wireless headphones",
    "wireless headphones",
    "wireless earbuds",
    "wireless earbuds",
    "bluetooth speaker",
    "bluetooth speaker",
    "bluetooth speaker",
    "bluetooth speaker",
    "gaming mouse",
    "gaming mouse",
    "laptop backpack",
    "smart watch",
    "headphones",
    "headphones",
    "bluetooth earbuds",
]


# ---------------------------------------------------------
# COUNT SEARCH FREQUENCY
# ---------------------------------------------------------

def count_searches(search_history: list[str]) -> Counter:
    """Count how many times each query was searched."""

    normalized_queries = [
        query.lower().strip()
        for query in search_history
        if query.strip()
    ]

    return Counter(normalized_queries)


# ---------------------------------------------------------
# GET POPULAR SEARCHES
# ---------------------------------------------------------

def get_popular_searches(
    search_counts: Counter,
    limit: int = 5,
) -> list[tuple[str, int]]:

    if limit <= 0:
        return []

    # Sort by frequency descending, then query alphabetically
    ranked_queries = sorted(
        search_counts.items(),
        key=lambda item: (-item[1], item[0]),
    )

    return ranked_queries[:limit]


# ---------------------------------------------------------
# PREFIX-BASED POPULAR SUGGESTIONS
# ---------------------------------------------------------

def popular_suggestions(
    search_counts: Counter,
    prefix: str,
    limit: int = 5,
) -> list[tuple[str, int]]:

    prefix = prefix.lower().strip()

    if not prefix or limit <= 0:
        return []

    matching_queries = {
        query: count
        for query, count in search_counts.items()
        if query.startswith(prefix)
    }

    return get_popular_searches(
        Counter(matching_queries),
        limit,
    )


# ---------------------------------------------------------
# TESTS
# ---------------------------------------------------------

def main():

    print("=" * 65)
    print("SESSION 22: POPULAR SEARCH SUGGESTIONS")
    print("=" * 65)

    search_counts = count_searches(SEARCH_HISTORY)

    print("\nSearch Frequency")
    print("-" * 65)

    for query, count in sorted(
        search_counts.items(),
        key=lambda item: (-item[1], item[0]),
    ):
        print(f"{query}: {count}")

    print("\nTop 5 Popular Searches")
    print("-" * 65)

    top_searches = get_popular_searches(
        search_counts,
        limit=5,
    )

    for rank, (query, count) in enumerate(
        top_searches,
        start=1,
    ):
        print(f"Rank {rank}: {query} ({count} searches)")

    # -----------------------------------------------------
    # PREFIX SUGGESTIONS
    # -----------------------------------------------------

    print("\nPopular Prefix Suggestions")
    print("-" * 65)

    for prefix in ["wire", "blue", "head", "xyz"]:

        suggestions = popular_suggestions(
            search_counts,
            prefix,
            limit=3,
        )

        print(f"\nPrefix: {prefix}")

        if suggestions:
            for query, count in suggestions:
                print(f"{query} ({count} searches)")
        else:
            print("No popular searches found")

    # -----------------------------------------------------
    # VERIFICATION
    # -----------------------------------------------------

    print("\n" + "=" * 65)
    print("SESSION 22: TESTS")
    print("=" * 65)

    print("\nTest 1: Frequency counting")
    print(
        "Passed:",
        search_counts["wireless headphones"] == 3,
    )

    print("\nTest 2: Most popular query")
    print(
        "Passed:",
        top_searches[0][0] == "bluetooth speaker",
    )

    print("\nTest 3: Prefix filtering")
    wire_results = popular_suggestions(
        search_counts,
        "wire",
    )

    print(f"Observed: {wire_results}")
    print(
        "Passed:",
        all(query.startswith("wire") for query, _ in wire_results),
    )

    print("\nTest 4: Popularity sorting")
    print(
        "Passed:",
        all(
            wire_results[i][1] >= wire_results[i + 1][1]
            for i in range(len(wire_results) - 1)
        ),
    )

    print("\nTest 5: Unknown prefix")
    print(
        "Passed:",
        popular_suggestions(search_counts, "xyz") == [],
    )

    print("\nTest 6: Empty prefix")
    print(
        "Passed:",
        popular_suggestions(search_counts, "") == [],
    )

    print("\nTest 7: Limit")
    print(
        "Passed:",
        len(get_popular_searches(search_counts, 2)) == 2,
    )

    print("\nSession 22 completed.")


if __name__ == "__main__":
    main()
