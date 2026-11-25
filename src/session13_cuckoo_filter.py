
import hashlib


class CuckooFilter:
    def __init__(self, bucket_count=50, bucket_size=2):
        self.bucket_count = bucket_count
        self.bucket_size = bucket_size
        self.buckets = [[] for _ in range(bucket_count)]

    def _hash(self, item):
        digest = hashlib.sha256(str(item).encode()).hexdigest()
        return int(digest, 16)

    def _fingerprint(self, item):
        # Store a short fingerprint of the item
        return self._hash(item) % 255 + 1

    def _index1(self, item):
        return self._hash(item) % self.bucket_count

    def _index2(self, index1, fingerprint):
        fingerprint_hash = self._hash(fingerprint)
        return (index1 ^ fingerprint_hash) % self.bucket_count

    def contains(self, item):
        fingerprint = self._fingerprint(item)

        index1 = self._index1(item)
        index2 = self._index2(index1, fingerprint)

        return (
            fingerprint in self.buckets[index1]
            or fingerprint in self.buckets[index2]
        )

    def add(self, item):
        fingerprint = self._fingerprint(item)

        index1 = self._index1(item)
        index2 = self._index2(index1, fingerprint)

        # Try the first bucket
        if len(self.buckets[index1]) < self.bucket_size:
            self.buckets[index1].append(fingerprint)
            return True

        # Try the second bucket
        if len(self.buckets[index2]) < self.bucket_size:
            self.buckets[index2].append(fingerprint)
            return True

        # Simplified relocation: move one fingerprint
        # to its alternate bucket
        old_fingerprint = self.buckets[index1][0]
        self.buckets[index1][0] = fingerprint

        alternate = self._index2(index1, old_fingerprint)

        if len(self.buckets[alternate]) < self.bucket_size:
            self.buckets[alternate].append(old_fingerprint)
            return True

        # Restore if relocation fails
        self.buckets[index1][0] = old_fingerprint
        return False

    def remove(self, item):
        fingerprint = self._fingerprint(item)

        index1 = self._index1(item)
        index2 = self._index2(index1, fingerprint)

        if fingerprint in self.buckets[index1]:
            self.buckets[index1].remove(fingerprint)
            return True

        if fingerprint in self.buckets[index2]:
            self.buckets[index2].remove(fingerprint)
            return True

        return False


# -------------------------------
# TESTING CUCKOO FILTER
# -------------------------------

print("=" * 55)
print("SESSION 13: CUCKOO FILTER")
print("=" * 55)

cf = CuckooFilter(bucket_count=50, bucket_size=2)

products = ["P101", "P102", "P103", "P104", "P105"]

print("\nInserting Products")

for product in products:
    result = cf.add(product)
    print(product, "inserted:", result)

print("\nChecking Products")

for product in products:
    print(product, "present:", cf.contains(product))

print("\nDeleting P103")
print("Deletion successful:", cf.remove("P103"))

print("\nChecking After Deletion")

for product in products:
    print(product, "present:", cf.contains(product))

print("\nCuckoo Filter Result")
print("P103 removed:", not cf.contains("P103"))
print("Other products remain:", all(
    cf.contains(product)
    for product in ["P101", "P102", "P104", "P105"]
))
