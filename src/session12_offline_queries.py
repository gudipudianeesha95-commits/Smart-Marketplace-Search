import random
import math


# Sample product-view events
events = [
    "P101", "P102", "P101", "P103",
    "P104", "P102", "P105", "P103",
    "P101", "P106", "P104", "P105"
]

# Queries use zero-based inclusive indexes
queries = [
    (0, 4),
    (2, 7),
    (0, 11),
    (5, 9),
    (3, 3)
]


# --------------------------------------------------
# METHOD 1: NAIVE RANGE QUERY
# --------------------------------------------------

def naive_distinct_count(arr, left, right):
    return len(set(arr[left:right + 1]))


# --------------------------------------------------
# METHOD 2: SQUARE-ROOT DECOMPOSITION
# --------------------------------------------------

class SqrtDistinct:
    def __init__(self, arr):
        self.arr = arr
        self.n = len(arr)

        self.block_size = max(1, int(math.sqrt(self.n)))
        self.block_sets = []

        # Store distinct product IDs in each block
        for start in range(0, self.n, self.block_size):
            end = min(start + self.block_size, self.n)

            block = set(arr[start:end])
            self.block_sets.append(block)

    def query(self, left, right):
        distinct = set()

        # Process elements until we reach a block boundary
        while left <= right and left % self.block_size != 0:
            distinct.add(self.arr[left])
            left += 1

        # Process complete blocks
        while left + self.block_size - 1 <= right:
            block_id = left // self.block_size
            distinct.update(self.block_sets[block_id])
            left += self.block_size

        # Process remaining elements
        while left <= right:
            distinct.add(self.arr[left])
            left += 1

        return len(distinct)


# --------------------------------------------------
# METHOD 3: MO'S ALGORITHM
# --------------------------------------------------

def mo_distinct_count(arr, queries):
    n = len(arr)
    block_size = max(1, int(math.sqrt(n)))

    # Attach original query index
    ordered_queries = []

    for index, (left, right) in enumerate(queries):
        ordered_queries.append(
            (left, right, index)
        )

    # Sort queries by block of left endpoint,
    # then by right endpoint.
    ordered_queries.sort(
        key=lambda query: (
            query[0] // block_size,
            query[1]
        )
    )

    frequency = {}
    distinct = 0

    current_left = 0
    current_right = -1

    movement_count = 0

    answers = [0] * len(queries)

    def add(position):
        nonlocal distinct

        product_id = arr[position]

        if frequency.get(product_id, 0) == 0:
            distinct += 1

        frequency[product_id] = (
            frequency.get(product_id, 0) + 1
        )

    def remove(position):
        nonlocal distinct

        product_id = arr[position]

        frequency[product_id] -= 1

        if frequency[product_id] == 0:
            distinct -= 1

    for left, right, original_index in ordered_queries:

        # Expand or shrink the current range
        while current_left > left:
            current_left -= 1
            add(current_left)
            movement_count += 1

        while current_right < right:
            current_right += 1
            add(current_right)
            movement_count += 1

        while current_left < left:
            remove(current_left)
            current_left += 1
            movement_count += 1

        while current_right > right:
            remove(current_right)
            current_right -= 1
            movement_count += 1

        answers[original_index] = distinct

    return answers, movement_count


# --------------------------------------------------
# MAIN PROGRAM
# --------------------------------------------------

if __name__ == "__main__":

    print("=" * 50)
    print("SESSION 12: OFFLINE QUERY PROCESSING")
    print("=" * 50)

    print("\nProduct-view events:")
    print(events)

    print("\nQueries:")
    print(queries)

    sqrt_method = SqrtDistinct(events)

    mo_answers, movement_count = mo_distinct_count(
        events,
        queries
    )

    all_correct = True

    print("\n" + "-" * 50)
    print("QUERY RESULTS")
    print("-" * 50)

    for index, (left, right) in enumerate(queries):

        naive_result = naive_distinct_count(
            events,
            left,
            right
        )

        sqrt_result = sqrt_method.query(
            left,
            right
        )

        mo_result = mo_answers[index]

        correct = (
            naive_result == sqrt_result
            == mo_result
        )

        all_correct = all_correct and correct

        print(
            f"\nQuery {index + 1}: [{left}, {right}]"
        )

        print(f"Naive result: {naive_result}")
        print(f"Sqrt result:  {sqrt_result}")
        print(f"Mo result:    {mo_result}")
        print(f"Correctness:  {correct}")

    print("\n" + "-" * 50)
    print("PERFORMANCE MEASUREMENT")
    print("-" * 50)

    print(f"Array size: {len(events)}")
    print(f"Number of queries: {len(queries)}")
    print(f"Block size: {sqrt_method.block_size}")
    print(f"Mo query movement count: {movement_count}")

    print("\n" + "-" * 50)
    print(f"All methods agree: {all_correct}")

def run_large_benchmark():
    print("\n" + "=" * 50)
    print("SESSION 12: LARGE BENCHMARK")
    print("=" * 50)

    # Fixed seed makes the test reproducible
    rng = random.Random(42)

    # Generate 500 product-view events
    events = [
        f"P{100 + rng.randrange(50)}"
        for _ in range(500)
    ]

    # Generate 300 random range queries
    queries = []

    for _ in range(300):
        left = rng.randrange(len(events))
        right = rng.randrange(left, len(events))
        queries.append((left, right))

    # Naive method: count all positions examined
    naive_positions = sum(
        right - left + 1
        for left, right in queries
    )

    # Calculate correct answers using naive method
    expected_answers = [
        naive_distinct_count(events, left, right)
        for left, right in queries
    ]

    # Calculate answers using Mo's algorithm
    mo_answers, mo_movements = mo_distinct_count(
        events, queries
    )

    print("Dataset size:", len(events))
    print("Number of queries:", len(queries))
    print("Naive positions examined:", naive_positions)
    print("Mo pointer movements:", mo_movements)

    print(
        "All answers correct:",
        expected_answers == mo_answers
    )

    print(
        "Mo uses fewer movements:",
        mo_movements < naive_positions
    )


if __name__ == "__main__":
    run_large_benchmark()

from bisect import bisect_right


def run_sorted_block_trace():
    print("\n" + "=" * 50)
    print("SESSION 12: SORTED-BLOCK QUERY")
    print("=" * 50)

    data = [12, 5, 8, 20, 15, 3, 18, 7, 10, 25, 6, 14]

    block_size = 3

    # Divide data into blocks and sort each block
    sorted_blocks = []

    for start in range(0, len(data), block_size):
        block = data[start:start + block_size]
        sorted_blocks.append(sorted(block))

    print("Original data:", data)
    print("Block size:", block_size)
    print("Sorted blocks:", sorted_blocks)

    # Query: count values <= 15 in index range [2, 10]
    left = 2
    right = 10
    threshold = 15

    count = 0
    index = left

    print("\nQuery:")
    print(f"Count values <= {threshold} in range [{left}, {right}]")

    while index <= right:
        block_id = index // block_size
        block_start = block_id * block_size
        block_end = min(block_start + block_size - 1, len(data) - 1)

        # Use complete block when it fits inside query
        if index == block_start and block_end <= right:
            sorted_block = sorted_blocks[block_id]

            # Count values <= threshold using binary search
            block_count = bisect_right(sorted_block, threshold)

            count += block_count

            print(
                f"Full block {block_id}: {sorted_block}, "
                f"count <= {threshold}: {block_count}"
            )

            index = block_end + 1

        else:
            # Check individual values in partial block
            value = data[index]

            if value <= threshold:
                count += 1

            print(
                f"Partial index {index}: value={value}, "
                f"counted={value <= threshold}"
            )

            index += 1

    print("\nFinal count:", count)


if __name__ == "__main__":
    run_sorted_block_trace()

def run_sqrt_distinct_trace():
    print("\n" + "=" * 50)
    print("SESSION 12: SQRT DISTINCT QUERY TRACE")
    print("=" * 50)

    events = [
        "P101", "P102", "P101",
        "P103", "P104", "P102",
        "P105", "P103", "P101",
        "P106", "P104", "P105"
    ]

    block_size = 3
    left = 2
    right = 7

    # Build sets for each block
    blocks = []

    for start in range(0, len(events), block_size):
        block = set(events[start:start + block_size])
        blocks.append(block)

    print("Events:", events)
    print("Block size:", block_size)
    print("Blocks:", blocks)
    print(f"\nQuery range: [{left}, {right}]")

    distinct_products = set()
    index = left

    while index <= right:
        block_id = index // block_size
        block_start = block_id * block_size
        block_end = min(
            block_start + block_size - 1,
            len(events) - 1
        )

        # Use a complete block
        if index == block_start and block_end <= right:
            print(f"Full block {block_id}: {blocks[block_id]}")

            distinct_products.update(blocks[block_id])
            index = block_end + 1

        else:
            product = events[index]
            print(f"Partial index {index}: {product}")

            distinct_products.add(product)
            index += 1

    print("\nDistinct products:", distinct_products)
    print("Distinct count:", len(distinct_products))


if __name__ == "__main__":
    run_sqrt_distinct_trace()
