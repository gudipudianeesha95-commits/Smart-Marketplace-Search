
import random
import math
from tdigest import TDigest


def exact_percentile(values, percentile):
    """Calculate percentile using the nearest-rank method."""
    sorted_values = sorted(values)
    rank = math.ceil((percentile / 100) * len(sorted_values))
    return sorted_values[max(0, rank - 1)]


print("=" * 65)
print("SESSION 16: LATENCY PERCENTILES WITH T-DIGEST")
print("=" * 65)

# --------------------------------------------------
# 1. Generate simulated search response times
# --------------------------------------------------

rng = random.Random(42)
latencies = []

for _ in range(10000):
    chance = rng.random()

    if chance < 0.01:
        # Very slow requests
        latency = rng.uniform(500, 1500)
    elif chance < 0.06:
        # Moderately slow requests
        latency = rng.uniform(100, 500)
    else:
        # Normal search requests
        latency = rng.uniform(10, 100)

    latencies.append(latency)

print("\nInput Fixture")
print("Total requests:", len(latencies))
print("Minimum latency:", round(min(latencies), 2), "ms")
print("Maximum latency:", round(max(latencies), 2), "ms")

# --------------------------------------------------
# 2. Calculate exact percentiles
# --------------------------------------------------

percentiles = [50, 95, 99]

exact_results = {}

for p in percentiles:
    exact_results[p] = exact_percentile(latencies, p)

print("\nExact Percentiles")
for p in percentiles:
    print(f"p{p}: {exact_results[p]:.2f} ms")

# --------------------------------------------------
# 3. Test t-digest with different compression settings
# --------------------------------------------------

# Smaller delta generally retains more centroids
# and may improve accuracy, using more memory.

settings = [
    ("High compression", 0.05),
    ("Medium compression", 0.01),
    ("Low compression", 0.005),
]

print("\nT-Digest Comparison")
print("-" * 65)

for label, delta in settings:
    digest = TDigest(delta=delta)

    for latency in latencies:
        digest.update(latency)

    digest.compress()

    centroids = digest.centroids_to_list()
    centroid_count = len(centroids)

    print(f"\n{label} (delta={delta})")
    print(f"{'Percentile':<15}{'Exact (ms)':>15}"
          f"{'Estimate (ms)':>18}{'Error (ms)':>15}")

    for p in percentiles:
        exact = exact_results[p]
        estimated = digest.percentile(p)
        error = abs(estimated - exact)

        print(
            f"p{p:<14}"
            f"{exact:>15.2f}"
            f"{estimated:>18.2f}"
            f"{error:>15.2f}"
        )

    print("Centroids:", centroid_count)
    print("Exact stored values:", len(latencies))
    print("Compression ratio:",
          round(len(latencies) / max(centroid_count, 1), 2))

print("\nSession 16 Result")
print("Exact percentiles calculated:", True)
print("T-digest estimates generated:", True)
print("Percentiles tested: p50, p95, p99")
print("Latency unit: milliseconds")
