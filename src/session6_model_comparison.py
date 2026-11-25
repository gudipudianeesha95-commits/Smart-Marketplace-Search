
from search import load_products, linear_search
import time


def create_dataset(products, size):
    """
    Create a larger dataset by repeating existing products.
    """

    dataset = []

    while len(dataset) < size:
        dataset.extend(products)

    return dataset[:size]


def build_category_index(products):
    """
    Build a hash-based index using product category.
    """

    category_index = {}

    for product in products:
        category = product["category"].lower()

        if category not in category_index:
            category_index[category] = []

        category_index[category].append(product)

    return category_index


def indexed_search(category_index, category, max_price):
    """
    Search only the products belonging to the requested category.
    """

    target_category = category.lower()

    candidates = category_index.get(target_category, [])

    results = []
    comparisons = 0

    for product in candidates:
        comparisons += 1

        if (
            product["price"] <= max_price
            and product["stock"] > 0
        ):
            results.append(product)

    return results, comparisons


def run_session6():
    products = load_products()

    dataset_sizes = [20, 100, 1000, 10000]

    category = "Laptops"
    max_price = 60000

    print("=" * 65)
    print("SESSION 6: COMPUTATIONAL MODEL COMPARISON")
    print("=" * 65)

    for size in dataset_sizes:
        dataset = create_dataset(products, size)

        print("\nDataset size:", size)
        print("-" * 65)

        # Model 1: Linear scan
        start = time.perf_counter()

        scan_results, scan_checks = linear_search(
            dataset,
            category,
            max_price
        )

        scan_time = time.perf_counter() - start

        # Model 2: Build hash-based category index
        start = time.perf_counter()

        category_index = build_category_index(dataset)

        index_build_time = time.perf_counter() - start

        # Search using the index
        start = time.perf_counter()

        index_results, index_checks = indexed_search(
            category_index,
            category,
            max_price
        )

        index_search_time = time.perf_counter() - start

        # Correctness check
        scan_ids = sorted(
            product["product_id"] for product in scan_results
        )

        index_ids = sorted(
            product["product_id"] for product in index_results
        )

        correctness = scan_ids == index_ids

        print("Linear scan:")
        print("  Products checked:", scan_checks)
        print("  Matching products:", len(scan_results))
        print("  Search time:", scan_time, "seconds")

        print("\nHash-based category index:")
        print("  Index build time:", index_build_time, "seconds")
        print("  Products checked:", index_checks)
        print("  Matching products:", len(index_results))
        print("  Search time:", index_search_time, "seconds")

        print("\nCorrectness:", correctness)

        # Model 3: Batch search
        batch_queries = [
            ("Laptops", 60000),
            ("Smartphones", 30000),
            ("Accessories", 5000),
            ("Laptops", 80000),
            ("Smartphones", 50000),
        ]

        start = time.perf_counter()

        batch_results = []

        for query_category, query_price in batch_queries:
            result, checks = indexed_search(
                category_index,
                query_category,
                query_price
            )

            batch_results.append(result)

        batch_time = time.perf_counter() - start

        print("\nBatch search:")
        print("  Number of queries:", len(batch_queries))
        print("  Total matching products:",
              sum(len(result) for result in batch_results))
        print("  Batch execution time:", batch_time, "seconds")

    print("\n" + "=" * 65)
    print("SESSION 6 COMPARISON COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    run_session6()
