
import hashlib
import itertools
import re


def tokenize(text):
    """Convert text into lowercase words."""
    return re.findall(r"[a-z0-9]+", text.lower())


def make_shingles(text, k=2):
    """Create word-based k-shingles."""
    words = tokenize(text)

    if len(words) < k:
        return {tuple(words)}

    return {
        tuple(words[i:i + k])
        for i in range(len(words) - k + 1)
    }


def jaccard_similarity(set_a, set_b):
    """Calculate exact Jaccard similarity."""
    if not set_a and not set_b:
        return 1.0

    union = set_a | set_b

    if not union:
        return 0.0

    return len(set_a & set_b) / len(union)


def stable_hash(value, seed):
    """Create a reproducible hash value."""
    text = f"{seed}:{value}".encode()
    digest = hashlib.sha256(text).digest()
    return int.from_bytes(digest[:8], "big")


def minhash_signature(shingles, num_hashes=100):
    """Generate a MinHash signature."""
    if not shingles:
        return [0] * num_hashes

    signature = []

    for seed in range(num_hashes):
        minimum = min(
            stable_hash(shingle, seed)
            for shingle in shingles
        )
        signature.append(minimum)

    return signature


def minhash_similarity(signature_a, signature_b):
    """Estimate Jaccard similarity from signatures."""
    matches = sum(
        a == b
        for a, b in zip(signature_a, signature_b)
    )

    return matches / len(signature_a)


def lsh_candidates(signatures, bands=20, rows=5):
    """Generate candidate pairs using LSH banding."""
    buckets = {}

    for item_id, signature in signatures.items():
        for band in range(bands):
            start = band * rows
            end = start + rows
            band_values = tuple(signature[start:end])

            key = (band, band_values)
            buckets.setdefault(key, []).append(item_id)

    candidates = set()

    for item_ids in buckets.values():
        if len(item_ids) > 1:
            for pair in itertools.combinations(
                sorted(item_ids), 2
            ):
                candidates.add(pair)

    return candidates


def simhash(text, bits=64):
    """Create a simple word-based SimHash fingerprint."""
    words = tokenize(text)
    vector = [0] * bits

    for word in words:
        value = stable_hash(word, 999)

        for bit in range(bits):
            if (value >> bit) & 1:
                vector[bit] += 1
            else:
                vector[bit] -= 1

    fingerprint = 0

    for bit in range(bits):
        if vector[bit] >= 0:
            fingerprint |= 1 << bit

    return fingerprint


def hamming_distance(hash_a, hash_b):
    """Count different bits between two fingerprints."""
    return (hash_a ^ hash_b).bit_count()


print("=" * 65)
print("SESSION 17: DUPLICATE LISTINGS AND LSH")
print("=" * 65)

products = {
    "P101": "Wireless Bluetooth headphones with noise cancellation",
    "P102": "Bluetooth wireless headphones noise cancelling",
    "P103": "Gaming laptop with 16GB RAM and SSD",
    "P104": "Laptop for gaming with SSD and 16 GB RAM",
    "P105": "Stainless steel water bottle 1 litre",
    "P106": "Stainless steel bottle one litre",
    "P107": "USB C fast charging cable",
}

# --------------------------------------------------
# 1. Create shingles
# --------------------------------------------------

shingles = {
    product_id: make_shingles(description, k=2)
    for product_id, description in products.items()
}

print("\nShingle Examples")
for product_id in ["P101", "P102"]:
    print(product_id, ":", len(shingles[product_id]), "shingles")

# --------------------------------------------------
# 2. Exact Jaccard similarity
# --------------------------------------------------

labelled_pairs = [
    ("P101", "P102"),
    ("P103", "P104"),
    ("P105", "P106"),
    ("P101", "P103"),
]

print("\nExact Jaccard Similarity")
print(f"{'Pair':<15}{'Jaccard':>12}")

for a, b in labelled_pairs:
    score = jaccard_similarity(shingles[a], shingles[b])
    print(f"{a}-{b:<10}{score:>12.3f}")

# --------------------------------------------------
# 3. MinHash signatures
# --------------------------------------------------

num_hashes = 100

signatures = {
    product_id: minhash_signature(
        product_shingles, num_hashes
    )
    for product_id, product_shingles in shingles.items()
}

print("\nMinHash Similarity")
print(f"{'Pair':<15}{'Exact':>12}{'MinHash':>12}")

for a, b in labelled_pairs:
    exact = jaccard_similarity(shingles[a], shingles[b])
    estimate = minhash_similarity(
        signatures[a], signatures[b]
    )

    print(f"{a}-{b:<10}{exact:>12.3f}{estimate:>12.3f}")

# --------------------------------------------------
# 4. LSH candidate generation
# --------------------------------------------------

bands = 20
rows = 5

candidates = lsh_candidates(
    signatures,
    bands=bands,
    rows=rows,
)

print("\nLSH Configuration")
print("Number of hashes:", num_hashes)
print("Bands:", bands)
print("Rows per band:", rows)
print("Candidate pairs:", len(candidates))

print("\nLSH Candidates with Exact Verification")
threshold = 0.30

for a, b in sorted(candidates):
    exact = jaccard_similarity(shingles[a], shingles[b])

    print(
        f"{a}-{b} | Exact Jaccard: {exact:.3f} | "
        f"Similar: {exact >= threshold}"
    )

# --------------------------------------------------
# 5. SimHash and Hamming distance
# --------------------------------------------------

fingerprints = {
    product_id: simhash(description)
    for product_id, description in products.items()
}

print("\nSimHash Hamming Distance")
print(f"{'Pair':<15}{'Distance':>12}")

for a, b in labelled_pairs:
    distance = hamming_distance(
        fingerprints[a], fingerprints[b]
    )

    print(f"{a}-{b:<10}{distance:>12}")

print("\nSession 17 Result")
print("Shingles generated:", True)
print("MinHash signatures generated:", True)
print("LSH candidates generated:", True)
print("SimHash fingerprints generated:", True)
print("Exact verification performed:", True)
