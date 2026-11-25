
import sys
from pathlib import Path
from time import perf_counter

sys.path.insert(0, str(Path(__file__).resolve().parent))

from search import load_products


# Create a larger dataset by repeating the original products
def create_dataset(original_products, size):
    products = []

    for i in range(size):
        product = original_products[i % len(original_products)].copy()
        product["product_id"] = f"TEST{i + 1:04d}"
        products.append(product)

    return products


# Method A: Search products directly
def direct_search(products, category, max_price):
    results = []
    comparisons = 0

    for product in products:
        comparisons += 1

        if (
            product["category"].lower() == category.lower()
            and product["price"] <= max_price
            and product["stock"] > 0
        ):
            results.append(product["product_id"])

    return results, comparisons


# Method B: Search using indirect references
def indirect_search(products, indices, category, max_price):
    results = []
    comparisons = 0

    for index in indices:
        product = products[index]
        comparisons += 1

        if (
            product["category"].lower() == category.lower()
            and product["price"] <= max_price
            and product["stock"] > 0
        ):
            results.append(product["product_id"])

    return results, comparisons


# Measure average time across repeated searches
def measure_search(search_function, *args, repetitions=500):
    start_time = perf_counter()

    for _ in range(repetitions):
        results, comparisons = search_function(*args)

    end_time = perf_counter()

    average_time = (end_time - start_time) / repetitions

    return results, comparisons, average_time


def main():
    original_products = load_products()

    print("STORAGE REPRESENTATION COMPARISON")
    print("=" * 60)

    for size in [20, 100, 1000]:
        products = create_dataset(original_products, size)

        # Indirect references: list of product positions
        indices = list(range(len(products)))

        direct_results, direct_count, direct_time = measure_search(
            direct_search,
            products,
            "Laptops",
            60000
        )

        indirect_results, indirect_count, indirect_time = measure_search(
            indirect_search,
            products,
            indices,
            "Laptops",
            60000
        )

        print(f"\nDataset size: {size}")

        print("\nDirect Search")
        print("Products checked:", direct_count)
        print("Average time:", direct_time * 1_000_000, "microseconds")

        print("\nIndirect Search")
        print("Products checked:", indirect_count)
        print("Average time:", indirect_time * 1_000_000, "microseconds")

        print("\nCorrectness:", direct_results == indirect_results)

        print("-" * 60)


if __name__ == "__main__":
    main()
