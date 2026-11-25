
import hashlib
import math


class HyperLogLog:
    def __init__(self, precision=10):
        self.precision = precision
        self.register_count = 1 << precision
        self.registers = [0] * self.register_count

    def _hash(self, item):
        digest = hashlib.sha256(str(item).encode()).digest()
        return int.from_bytes(digest[:8], "big")

    def add(self, item):
        hashed = self._hash(item)

        # Use the first precision bits to select a register
        index = hashed >> (64 - self.precision)

        # Remaining bits are used to calculate the rank
        remaining_bits = hashed & (
            (1 << (64 - self.precision)) - 1
        )

        remaining_count = 64 - self.precision

        if remaining_bits == 0:
            rank = remaining_count + 1
        else:
            rank = (
                remaining_count
                - remaining_bits.bit_length()
                + 1
            )

        self.registers[index] = max(
            self.registers[index], rank
        )

    def estimate(self):
        m = self.register_count

        if m == 16:
            alpha = 0.673
        elif m == 32:
            alpha = 0.697
        elif m == 64:
            alpha = 0.709
        else:
            alpha = 0.7213 / (1 + 1.079 / m)

        total = sum(
            2.0 ** (-register)
            for register in self.registers
        )

        raw_estimate = alpha * m * m / total

        # Small-range correction
        zero_registers = self.registers.count(0)

        if raw_estimate <= 2.5 * m and zero_registers > 0:
            return m * math.log(m / zero_registers)

        return raw_estimate


# ----------------------------------
# SESSION 14: HYPERLOGLOG
# ----------------------------------

print("=" * 55)
print("SESSION 14: HYPERLOGLOG")
print("=" * 55)

hll = HyperLogLog(precision=10)

# Create 10,000 unique product IDs
products = [
    f"P{i:05d}"
    for i in range(10000)
]

# Add each product twice to demonstrate duplicate handling
for product in products:
    hll.add(product)
    hll.add(product)

exact_count = len(set(products))
estimated_count = hll.estimate()

error = abs(estimated_count - exact_count)
relative_error = (error / exact_count) * 100

expected_error = (
    1.04 / math.sqrt(hll.register_count)
) * 100

print("\nDataset Information")
print("Total product events:", len(products) * 2)
print("Exact unique products:", exact_count)

print("\nHyperLogLog Configuration")
print("Precision:", hll.precision)
print("Number of registers:", hll.register_count)
print("Register memory:", len(hll.registers), "bytes")

print("\nEstimation Results")
print("Estimated unique products:", round(estimated_count))
print("Absolute error:", round(error, 2))
print("Relative error:", round(relative_error, 2), "%")
print("Expected standard error:", round(expected_error, 2), "%")

print("\nSession 14 Result")
print("Estimate generated:", estimated_count > 0)
print("Duplicates handled approximately:", estimated_count < 20000)
