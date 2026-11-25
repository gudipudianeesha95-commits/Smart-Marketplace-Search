
from search import load_products, linear_search
import cProfile
import pstats


def profile_search():
    products = load_products()

    # Create a larger dataset using the existing products
    large_dataset = products * 1000

    print("Dataset size:", len(large_dataset))

    # Run the search repeatedly to get a measurable workload
    for _ in range(100):
        results, comparisons = linear_search(
            large_dataset,
            "Laptops",
            60000
        )

    print("Products checked:", comparisons)
    print("Matching products:", len(results))


if __name__ == "__main__":
    profiler = cProfile.Profile()

    profiler.enable()
    profile_search()
    profiler.disable()

    stats = pstats.Stats(profiler)
    stats.sort_stats("cumulative")
    stats.print_stats(15)
