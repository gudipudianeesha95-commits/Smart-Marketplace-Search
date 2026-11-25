
import sys
from pathlib import Path
from time import perf_counter

# Add the src folder to Python's search path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from search import linear_search, load_products


# --------------------------------------------------
# 1. CREATE LARGER DATASETS
# --------------------------------------------------

def create_dataset(original_products, size):
    products = []

    for i in range(size):
        original = original_products[i % len(original_products)]

        # Copy the original product
        product = original.copy()

        # Give each product a unique ID
        product["product_id"] = f"TEST{i + 1:04d}"

        products.append(product)

    return products


# --------------------------------------------------
# 2. RUN BENCHMARK
# --------------------------------------------------

def run_benchmark():
    original_products = load_products()

    dataset_sizes = [20, 100, 1000]

    # Each block stores 4 product records
    block_size = 4

    print("\nLINEAR SEARCH BENCHMARK")
    print("=" * 60)

    for size in dataset_sizes:

        # Create dataset
        products = create_dataset(original_products, size)

        # Warm-up search
        linear_search(products, "Laptops", 60000)

        # Measure execution time
        start_time = perf_counter()

        results, comparisons = linear_search(
            products,
            "Laptops",
            60000
        )

        end_time = perf_counter()

        execution_time = end_time - start_time

        # --------------------------------------------------
        # 3. CORRECTNESS CHECK
        # --------------------------------------------------

        # Every 5th product in the original catalogue
        # is not necessarily a laptop, so calculate
        # expected results using the search conditions.

        expected_results = [
            product
            for product in products
            if (
                product["category"].lower() == "laptops"
                and product["price"] <= 60000
                and product["stock"] > 0
            )
        ]

        expected_ids = [
            product["product_id"]
            for product in expected_results
        ]

        actual_ids = [
            product["product_id"]
            for product in results
        ]

        correctness = actual_ids == expected_ids

        # --------------------------------------------------
        # 4. SIMULATE BLOCK READS
        # --------------------------------------------------

        simulated_block_reads = (
            size + block_size - 1
        ) // block_size

        # --------------------------------------------------
        # 5. DISPLAY RESULTS
        # --------------------------------------------------

        print(f"\nDataset size: {size}")

        print("Products checked:", comparisons)
        print("Matching products:", len(results))

        print(
            "Execution time:",
            execution_time,
            "seconds"
        )

        print("Correctness:", correctness)

        print("Block size:", block_size, "records")

        print(
            "Simulated block reads:",
            simulated_block_reads
        )

        print("Time complexity: O(n)")
        print("Space complexity: O(k)")

        print("-" * 60)


# --------------------------------------------------
# 6. PROGRAM ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    run_benchmark()
