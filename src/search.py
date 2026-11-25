
import csv
import time
from pathlib import Path


# Get the project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Location of the product CSV file
DATA_FILE = PROJECT_ROOT / "data" / "products.csv"


def load_products():
    """
    Load product information from the CSV file.
    Convert price, stock, and version into numeric values.
    """

    products = []

    with open(DATA_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["price"] = float(row["price"])
            row["stock"] = int(row["stock"])
            row["version"] = int(row["version"])

            products.append(row)

    return products


def linear_search(products, category, max_price):
    """
    Search products using linear search.

    Conditions:
    1. Product category must match.
    2. Product price must be within the maximum price.
    3. Product must be in stock.

    Returns:
    - Matching products
    - Number of products checked
    """

    results = []
    comparisons = 0

    # Session 5 optimization:
    # Convert the search category only once.
    target_category = category.lower()

    for product in products:
        comparisons += 1

        if (
            product["category"].lower() == target_category
            and product["price"] <= max_price
            and product["stock"] > 0
        ):
            results.append(product)

    return results, comparisons


def main():
    """
    Run the marketplace product search.
    """

    products = load_products()

    category = "Laptops"
    max_price = 60000

    start_time = time.perf_counter()

    results, comparisons = linear_search(
        products,
        category,
        max_price
    )

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    print("=" * 50)
    print("SMART MARKETPLACE PRODUCT SEARCH")
    print("=" * 50)

    print("Total products:", len(products))
    print("Category:", category)
    print("Maximum price:", max_price)

    print("\nMatching products:")

    for product in results:
        print(
            product["product_id"],
            "-",
            product["title"],
            "- Price:",
            product["price"]
        )

    print("\nPerformance Analysis")
    print("-" * 50)

    print("Products checked:", comparisons)
    print("Matching products:", len(results))
    print("Execution time:", execution_time, "seconds")

    print("Time complexity: O(n)")
    print("Space complexity: O(k)")

    print("=" * 50)


if __name__ == "__main__":
    main()
