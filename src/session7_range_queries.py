
import random
import time


# ============================================================
# 1. FENWICK TREE
# Supports point updates and range-sum queries
# ============================================================

class FenwickTree:
    def __init__(self, values):
        self.n = len(values)
        self.tree = [0] * (self.n + 1)

        for index, value in enumerate(values, start=1):
            self.add(index, value)

    def add(self, index, delta):
        # Index is 1-based
        while index <= self.n:
            self.tree[index] += delta
            index += index & -index

    def prefix_sum(self, index):
        total = 0

        while index > 0:
            total += self.tree[index]
            index -= index & -index

        return total

    def range_sum(self, left, right):
        # Empty range
        if left > right:
            return 0

        return self.prefix_sum(right) - self.prefix_sum(left - 1)


# ============================================================
# 2. LAZY SEGMENT TREE
# Supports range updates and range-sum queries
# ============================================================

class LazySegmentTree:
    def __init__(self, values):
        self.n = len(values)

        self.tree = [0] * (4 * self.n)
        self.lazy = [0] * (4 * self.n)

        self._build(values, 1, 0, self.n - 1)

    def _build(self, values, node, start, end):
        if start == end:
            self.tree[node] = values[start]
            return

        mid = (start + end) // 2

        self._build(values, node * 2, start, mid)
        self._build(values, node * 2 + 1, mid + 1, end)

        self.tree[node] = (
            self.tree[node * 2]
            + self.tree[node * 2 + 1]
        )

    def _push(self, node, start, end):
        pending = self.lazy[node]

        if pending == 0 or start == end:
            return

        mid = (start + end) // 2

        left_node = node * 2
        right_node = node * 2 + 1

        left_length = mid - start + 1
        right_length = end - mid

        self.tree[left_node] += pending * left_length
        self.tree[right_node] += pending * right_length

        self.lazy[left_node] += pending
        self.lazy[right_node] += pending

        self.lazy[node] = 0

    def _range_add(
        self, query_left, query_right, delta,
        node, start, end
    ):
        # No overlap
        if query_right < start or query_left > end:
            return

        # Complete overlap
        if query_left <= start and end <= query_right:
            self.tree[node] += delta * (end - start + 1)
            self.lazy[node] += delta
            return

        self._push(node, start, end)

        mid = (start + end) // 2

        self._range_add(
            query_left, query_right, delta,
            node * 2, start, mid
        )

        self._range_add(
            query_left, query_right, delta,
            node * 2 + 1, mid + 1, end
        )

        self.tree[node] = (
            self.tree[node * 2]
            + self.tree[node * 2 + 1]
        )

    def range_add(self, left, right, delta):
        # Public range uses 1-based inclusive positions
        if left > right:
            return

        self._range_add(
            left - 1, right - 1, delta,
            1, 0, self.n - 1
        )

    def _range_sum(
        self, query_left, query_right,
        node, start, end
    ):
        # No overlap
        if query_right < start or query_left > end:
            return 0

        # Complete overlap
        if query_left <= start and end <= query_right:
            return self.tree[node]

        self._push(node, start, end)

        mid = (start + end) // 2

        left_sum = self._range_sum(
            query_left, query_right,
            node * 2, start, mid
        )

        right_sum = self._range_sum(
            query_left, query_right,
            node * 2 + 1, mid + 1, end
        )

        return left_sum + right_sum

    def range_sum(self, left, right):
        if left > right:
            return 0

        return self._range_sum(
            left - 1, right - 1,
            1, 0, self.n - 1
        )


# ============================================================
# 3. SESSION 7 EXPERIMENT
# ============================================================

def run_session7():
    sales = [120, 80, 150, 90, 200, 110, 170, 130, 100, 160]

    print("=" * 65)
    print("SESSION 7: RANGE QUERIES AND LAZY UPDATES")
    print("=" * 65)

    print("\nDaily sales:", sales)

    # --------------------------------------------------------
    # Fenwick Tree experiment
    # --------------------------------------------------------

    fenwick = FenwickTree(sales)

    print("\nFENWICK TREE")
    print("-" * 65)

    print("Sales from Day 3 to Day 9:",
          fenwick.range_sum(3, 9))

    # Increase Day 4 sales by 30
    fenwick.add(4, 30)

    print("After adding 30 to Day 4:")
    print("Sales from Day 3 to Day 9:",
          fenwick.range_sum(3, 9))

    print("Single-day sales, Day 4:",
          fenwick.range_sum(4, 4))

    print("Full-range sales:",
          fenwick.range_sum(1, 10))

    print("Empty-range sales:",
          fenwick.range_sum(5, 4))

    # --------------------------------------------------------
    # Lazy Segment Tree experiment
    # --------------------------------------------------------

    segment_tree = LazySegmentTree(sales)
    updated_sales = sales.copy()

    print("\nLAZY SEGMENT TREE")
    print("-" * 65)

    print("Initial sales from Day 3 to Day 9:",
          segment_tree.range_sum(3, 9))

    # Add 10 to Days 3 through 6
    segment_tree.range_add(3, 6, 10)

    for i in range(2, 6):
        updated_sales[i] += 10

    # Add 5 to Days 5 through 8
    # This update overlaps the previous update
    segment_tree.range_add(5, 8, 5)

    for i in range(4, 8):
        updated_sales[i] += 5

    print("After overlapping range updates:")
    print("Tree range sum Day 3 to Day 9:",
          segment_tree.range_sum(3, 9))

    print("Array range sum Day 3 to Day 9:",
          sum(updated_sales[2:9]))

    print("Single-day query Day 5:",
          segment_tree.range_sum(5, 5))

    print("Full-range query:",
          segment_tree.range_sum(1, 10))

    print("Empty-range query:",
          segment_tree.range_sum(6, 5))

    print("Correctness:",
          segment_tree.range_sum(3, 9)
          == sum(updated_sales[2:9]))

    # --------------------------------------------------------
    # Randomized oracle testing
    # --------------------------------------------------------

    print("\nRANDOMIZED ORACLE TESTS")
    print("-" * 65)

    rng = random.Random(42)

    # Test Fenwick point updates against a normal array
    fenwick_test = FenwickTree(sales)
    array_test = sales.copy()

    fenwick_correct = True

    for _ in range(200):
        if rng.random() < 0.5:
            day = rng.randint(1, len(array_test))
            delta = rng.randint(-20, 20)

            fenwick_test.add(day, delta)
            array_test[day - 1] += delta

        else:
            left = rng.randint(1, len(array_test))
            right = rng.randint(left, len(array_test))

            expected = sum(array_test[left - 1:right])
            observed = fenwick_test.range_sum(left, right)

            if expected != observed:
                fenwick_correct = False
                break

    print("Fenwick randomized test:", fenwick_correct)

    # Test lazy range updates against a normal array
    segment_test = LazySegmentTree(sales)
    array_test = sales.copy()

    segment_correct = True

    for _ in range(200):
        left = rng.randint(1, len(array_test))
        right = rng.randint(left, len(array_test))

        if rng.random() < 0.5:
            delta = rng.randint(-10, 10)

            segment_test.range_add(left, right, delta)

            for i in range(left - 1, right):
                array_test[i] += delta

        else:
            expected = sum(array_test[left - 1:right])
            observed = segment_test.range_sum(left, right)

            if expected != observed:
                segment_correct = False
                break

    print("Lazy segment tree randomized test:",
          segment_correct)

    print("\n" + "=" * 65)
    print("SESSION 7 COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    run_session7()
