
from time import perf_counter
from statistics import mean

from search import load_products, linear_search


def create_dataset(products, size):
    dataset = []

    for i in range(size):
        product = products[i % len(products)].copy()
        product["product_id"] = f"TEST{i + 1:04d}"
        dataset.append(product)

    return dataset


def run_repeated_benchmark():
    products = load_products()

    dataset_sizes = [20, 100, 1000]
    number_of_runs = 5

    category = "Laptops"
    max_price = 60000

    print("=" * 60)
    print("SESSION 3: REPEATABLE PERFORMANCE TESTING")
    print("=" * 60)

    for size in dataset_sizes:
        dataset = create_dataset(products, size)

        # Warm-up run
        linear_search(dataset, category, max_price)

        times = []
        final_results = []
        final_checks = 0

        for run in range(number_of_runs):
            start = perf_counter()

            results, checks = linear_search(
                dataset,
                category,
                max_price
            )

            end = perf_counter()

            elapsed = end - start
            times.append(elapsed)

            final_results = results
            final_checks = checks

        average_time = mean(times)

        print(f"\nDataset size: {size}")
        print(f"Number of runs: {number_of_runs}")
        print(f"Products checked: {final_checks}")
        print(f"Matching products: {len(final_results)}")
        print(f"Average execution time: {average_time:.8f} seconds")
        print(f"Minimum execution time: {min(times):.8f} seconds")
        print(f"Maximum execution time: {max(times):.8f} seconds")
        print("Time complexity: O(n)")


if __name__ == "__main__":
    run_repeated_benchmark()
