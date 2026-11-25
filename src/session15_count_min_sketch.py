
import hashlib
import math


class CountMinSketch:
    def __init__(self, epsilon=0.05, delta=0.01):
        # Width controls the additive error
        self.width = math.ceil(math.e / epsilon)

        # Depth controls the probability of exceeding the error
        self.depth = math.ceil(math.log(1 / delta))

        self.table = [
            [0] * self.width
            for _ in range(self.depth)
        ]

    def _hash(self, item, row):
        text = f"{item}-{row}".encode()
        digest = hashlib.sha256(text).digest()

        return int.from_bytes(digest[:8], "big") % self.width

    def update(self, item, count=1):
        if count < 0:
            raise ValueError("Count-Min Sketch requires nonnegative updates")

        for row in range(self.depth):
            index = self._hash(item, row)
            self.table[row][index] += count

    def estimate(self, item):
        counters = []

        for row in range(self.depth):
            index = self._hash(item, row)
            counters.append(self.table[row][index])

        return min(counters)


# ----------------------------------
# SESSION 15: COUNT-MIN SKETCH
# ----------------------------------

print("=" * 55)
print("SESSION 15: COUNT-MIN SKETCH")
print("=" * 55)

cms = CountMinSketch(epsilon=0.05, delta=0.01)

# Skewed search-query stream
queries = (
    ["laptop"] * 500
    + ["mobile"] * 300
    + ["headphones"] * 120
    + ["tablet"] * 50
    + ["camera"] * 20
    + ["rare-query"] * 3
)

# Add all queries to the sketch
for query in queries:
    cms.update(query)

# Exact counts for comparison
exact_counts = {}

for query in queries:
    exact_counts[query] = exact_counts.get(query, 0) + 1

print("\nConfiguration")
print("Epsilon:", 0.05)
print("Delta:", 0.01)
print("Width:", cms.width)
print("Depth:", cms.depth)
print("Counter cells:", cms.width * cms.depth)

print("\nQuery Frequency Results")
print(
    f"{'Query':<15}"
    f"{'Exact':>10}"
    f"{'Estimate':>12}"
    f"{'Error':>10}"
)

for query in exact_counts:
    exact = exact_counts[query]
    estimated = cms.estimate(query)
    error = estimated - exact

    print(
        f"{query:<15}"
        f"{exact:>10}"
        f"{estimated:>12}"
        f"{error:>10}"
    )

print("\nSession 15 Result")
print("All estimates >= exact counts:", all(
    cms.estimate(query) >= exact_counts[query]
    for query in exact_counts
))
