
import math
import hashlib


class BloomFilter:
    def __init__(self, expected_items, false_positive_rate):
        self.expected_items = expected_items
        self.false_positive_rate = false_positive_rate

        # Calculate required number of bits
        self.size = math.ceil(
            -expected_items * math.log(false_positive_rate)
            / (math.log(2) ** 2)
        )

        # Calculate best number of hash functions
        self.hash_count = max(
            1,
            round((self.size / expected_items) * math.log(2))
        )

        # Store bits using a bytearray
        self.bit_array = bytearray((self.size + 7) // 8)

        self.items_added = 0

    def get_positions(self, item):
        # Create a SHA-256 hash
        digest = hashlib.sha256(item.encode("utf-8")).digest()

        # Split hash into two large numbers
        hash1 = int.from_bytes(digest[:16], "big")
        hash2 = int.from_bytes(digest[16:], "big")

        # Avoid a zero second hash
        if hash2 == 0:
            hash2 = 1

        positions = []

        # Double hashing
        for i in range(self.hash_count):
            position = (hash1 + i * hash2) % self.size
            positions.append(position)

        return positions

    def add(self, item):
        # Set all required bits to 1
        for position in self.get_positions(item):
            byte_index = position // 8
            bit_index = position % 8

            self.bit_array[byte_index] |= (1 << bit_index)

        self.items_added += 1

    def contains(self, item):
        # If any required bit is 0, item is definitely absent
        for position in self.get_positions(item):
            byte_index = position // 8
            bit_index = position % 8

            bit_value = (
                self.bit_array[byte_index] >> bit_index
            ) & 1

            if bit_value == 0:
                return False

        # All bits are 1: item may be present
        return True

    def expected_false_positive_rate(self):
        return (
            1 - math.exp(
                -self.hash_count * self.items_added / self.size
            )
        ) ** self.hash_count

    def memory_bytes(self):
        return len(self.bit_array)


def main():
    print("=" * 55)
    print("SESSION 13: BLOOM FILTER")
    print("=" * 55)

    # Create 100 product IDs that really exist
    existing_products = [
        f"P{i:03d}" for i in range(101, 201)
    ]

    # Create Bloom filter
    bloom = BloomFilter(
        expected_items=100,
        false_positive_rate=0.01
    )

    # Insert products
    for product_id in existing_products:
        bloom.add(product_id)

    print("\nBloom Filter Configuration")
    print("Expected items:", bloom.expected_items)
    print("Inserted items:", bloom.items_added)
    print("Bit array size:", bloom.size, "bits")
    print("Hash functions:", bloom.hash_count)
    print("Memory:", bloom.memory_bytes(), "bytes")

    # Test inserted products
    false_negatives = 0

    for product_id in existing_products:
        if not bloom.contains(product_id):
            false_negatives += 1

    print("\nInserted Product Test")
    print("Products tested:", len(existing_products))
    print("False negatives:", false_negatives)

    # Test product IDs that were not inserted
    absent_products = [
        f"P{i:05d}" for i in range(90000, 95000)
    ]

    false_positives = 0

    for product_id in absent_products:
        if bloom.contains(product_id):
            false_positives += 1

    measured_rate = (
        false_positives / len(absent_products)
    )

    expected_rate = bloom.expected_false_positive_rate()

    print("\nAbsent Product Test")
    print("Absent IDs tested:", len(absent_products))
    print("False positives:", false_positives)
    print("Measured false-positive rate:",
          round(measured_rate * 100, 3), "%")
    print("Expected false-positive rate:",
          round(expected_rate * 100, 3), "%")

    print("\nSession 13 Basic Bloom Filter Result")
    if false_negatives == 0:
        print("No false negatives: PASS")
    else:
        print("False negatives detected: FAIL")


if __name__ == "__main__":
    main()
