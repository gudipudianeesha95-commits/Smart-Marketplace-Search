
import math
import hashlib


class CountingBloomFilter:
    def __init__(self, expected_items, false_positive_rate=0.01):
        self.size = math.ceil(
            -expected_items * math.log(false_positive_rate)
            / (math.log(2) ** 2)
        )

        self.hash_count = round(
            (self.size / expected_items) * math.log(2)
        )

        # Each position stores a counter instead of a single bit
        self.counters = [0] * self.size

    def _positions(self, item):
        item = str(item).encode()

        digest = hashlib.sha256(item).digest()

        h1 = int.from_bytes(digest[:16], "big")
        h2 = int.from_bytes(digest[16:], "big")

        for i in range(self.hash_count):
            position = (h1 + i * h2) % self.size
            yield position

    def add(self, item):
        for position in self._positions(item):
            self.counters[position] += 1

    def contains(self, item):
        for position in self._positions(item):
            if self.counters[position] == 0:
                return False

        return True

    def remove(self, item):
        if not self.contains(item):
            return False

        for position in self._positions(item):
            if self.counters[position] > 0:
                self.counters[position] -= 1

        return True


# -------------------------------
# TESTING COUNTING BLOOM FILTER
# -------------------------------

print("=" * 55)
print("SESSION 13: COUNTING BLOOM FILTER")
print("=" * 55)

cbf = CountingBloomFilter(expected_items=100)

products = ["P101", "P102", "P103", "P104", "P105"]

for product in products:
    cbf.add(product)

print("\nBefore Deletion")

for product in products:
    print(product, ":", cbf.contains(product))

print("\nDeleting P103")
print("Deletion successful:", cbf.remove("P103"))

print("\nAfter Deletion")

for product in products:
    print(product, ":", cbf.contains(product))

print("\nCounting Bloom Filter Result")
print("P103 removed:", not cbf.contains("P103"))
print("Other products remain:", all(
    cbf.contains(product)
    for product in ["P101", "P102", "P104", "P105"]
))
