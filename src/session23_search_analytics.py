
"""
SESSION 23: SEARCH ANALYTICS

Analyzes marketplace search activity.
"""

from collections import Counter


# ---------------------------------------------------------
# SAMPLE SEARCH LOGS
# ---------------------------------------------------------

SEARCH_LOGS = [
    {"query": "wireless headphones", "category": "Audio", "results": 5},
    {"query": "wireless headphones", "category": "Audio", "results": 5},
    {"query": "wireless headphones", "category": "Audio", "results": 5},
    {"query": "bluetooth speaker", "category": "Audio", "results": 4},
    {"query": "bluetooth speaker", "category": "Audio", "results": 4},
    {"query": "gaming mouse", "category": "Electronics", "results": 3},
    {"query": "gaming mouse", "category": "Electronics", "results": 3},
    {"query": "laptop backpack", "category": "Bags", "results": 2},
    {"query": "smart watch", "category": "Wearables", "results": 6},
    {"query": "xyz product", "category": "Unknown", "results": 0},
    {"query": "rare headphones", "category": "Audio", "results": 0},
    {"query": "unknown item", "category": "Unknown", "results": 0},
]


# ---------------------------------------------------------
# SEARCH ANALYTICS
# ---------------------------------------------------------

def analyze_searches(search_logs: list[dict]) -> dict:
    """Calculate search analytics from search logs."""

    total_searches = len(search_logs)

    query_counts = Counter()
    category_counts = Counter()

    zero_result_searches = 0
    successful_searches = 0

    for log in search_logs:

        query = log["query"].lower().strip()
        category = log["category"]
        result_count = log["results"]

        if query:
            query_counts[query] += 1

        category_counts[category] += 1

        if result_count == 0:
            zero_result_searches += 1
        else:
            successful_searches += 1

    unique_queries = len(query_counts)

    if query_counts:
        most_popular_query = sorted(
            query_counts.items(),
            key=lambda item: (-item[1], item[0]),
        )[0]
    else:
        most_popular_query = ("None", 0)

    if total_searches > 0:
        success_rate = (
            successful_searches / total_searches
        ) * 100

        zero_result_rate = (
            zero_result_searches / total_searches
        ) * 100
    else:
        success_rate = 0.0
        zero_result_rate = 0.0

    return {
        "total_searches": total_searches,
        "unique_queries": unique_queries,
        "most_popular_query": most_popular_query,
        "category_counts": category_counts,
        "zero_result_searches": zero_result_searches,
        "successful_searches": successful_searches,
        "success_rate": success_rate,
        "zero_result_rate": zero_result_rate,
    }


# ---------------------------------------------------------
# DISPLAY ANALYTICS
# ---------------------------------------------------------

def display_analytics(analytics: dict) -> None:

    print("=" * 65)
    print("SESSION 23: SEARCH ANALYTICS DASHBOARD")
    print("=" * 65)

    print("\nOverall Search Metrics")
    print("-" * 65)

    print(f"Total searches: {analytics['total_searches']}")
    print(f"Unique queries: {analytics['unique_queries']}")

    popular_query, popular_count = (
        analytics["most_popular_query"]
    )

    print(f"Most popular query: {popular_query}")
    print(f"Search count: {popular_count}")

    print(
        "Successful searches: "
        f"{analytics['successful_searches']}"
    )

    print(
        "Zero-result searches: "
        f"{analytics['zero_result_searches']}"
    )

    print(
        "Search success rate: "
        f"{analytics['success_rate']:.2f}%"
    )

    print(
        "Zero-result rate: "
        f"{analytics['zero_result_rate']:.2f}%"
    )

    print("\nSearches by Category")
    print("-" * 65)

    for category, count in sorted(
        analytics["category_counts"].items()
    ):
        print(f"{category}: {count}")


# ---------------------------------------------------------
# TESTS
# ---------------------------------------------------------

def main():

    analytics = analyze_searches(SEARCH_LOGS)

    display_analytics(analytics)

    print("\n" + "=" * 65)
    print("SESSION 23: VERIFICATION")
    print("=" * 65)

    print("\nTest 1: Total searches")
    print(
        "Passed:",
        analytics["total_searches"] == 12,
    )

    print("\nTest 2: Unique queries")
    print(
        "Passed:",
        analytics["unique_queries"] == 8,
    )

    print("\nTest 3: Most popular query")
    print(
        "Passed:",
        analytics["most_popular_query"]
        == ("wireless headphones", 3),
    )

    print("\nTest 4: Zero-result searches")
    print(
        "Passed:",
        analytics["zero_result_searches"] == 3,
    )

    print("\nTest 5: Successful searches")
    print(
        "Passed:",
        analytics["successful_searches"] == 9,
    )

    print("\nTest 6: Success rate")
    print(
        "Passed:",
        analytics["success_rate"] == 75.0,
    )

    print("\nTest 7: Category counting")
    print(
        "Passed:",
        analytics["category_counts"]["Audio"] == 6,
    )

    print("\nSession 23 completed.")


if __name__ == "__main__":
    main()
