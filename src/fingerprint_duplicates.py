
# Session 4: Expected Complexity and Fingerprints

from collections import defaultdict


def fingerprint(text):
    """
    Create a deliberately small fingerprint.

    This is a teaching example designed to produce collisions.
    It is NOT a secure or production hash function.
    """
    return sum(ord(character) for character in text.lower()) % 10


def find_duplicates_with_fingerprints(descriptions):
    """
    Use fingerprints to find duplicate candidates.
    Verify candidates using exact string comparison.
    """

    buckets = defaultdict(list)

    # Group descriptions by fingerprint
    for description in descriptions:
        value = fingerprint(description)
        buckets[value].append(description)

    duplicate_pairs = []
    exact_comparisons = 0
    collision_pairs = []

    # Compare descriptions only within the same fingerprint bucket
    for value, items in buckets.items():

        for i in range(len(items)):
            for j in range(i + 1, len(items)):

                exact_comparisons += 1

                if items[i] == items[j]:
                    duplicate_pairs.append((items[i], items[j]))
                else:
                    collision_pairs.append((items[i], items[j]))

    return duplicate_pairs, collision_pairs, exact_comparisons


def find_duplicates_naive(descriptions):
    """
    Compare every pair of descriptions.
    """

    duplicate_pairs = []
    comparisons = 0

    for i in range(len(descriptions)):
        for j in range(i + 1, len(descriptions)):

            comparisons += 1

            if descriptions[i] == descriptions[j]:
                duplicate_pairs.append(
                    (descriptions[i], descriptions[j])
                )

    return duplicate_pairs, comparisons


def main():
    descriptions = [
        "Wireless Bluetooth Mouse",
        "Wireless Bluetooth Mouse",
        "Wireless Bluetooth Keyboard",
        "USB Type C Cable",
        "USB Type C Cable",
        "cat",
        "act",
    ]

    print("SESSION 4: FINGERPRINT DUPLICATE CHECK")
    print("-" * 50)

    print("\nProduct descriptions:")
    for description in descriptions:
        print("-", description)

    # Naive method
    naive_duplicates, naive_comparisons = (
        find_duplicates_naive(descriptions)
    )

    # Fingerprint method
    fingerprint_duplicates, collisions, fingerprint_comparisons = (
        find_duplicates_with_fingerprints(descriptions)
    )

    print("\nNAIVE METHOD")
    print("-" * 50)
    print("Duplicate pairs:", naive_duplicates)
    print("Exact comparisons:", naive_comparisons)

    print("\nFINGERPRINT METHOD")
    print("-" * 50)
    print("Duplicate pairs:", fingerprint_duplicates)
    print("Candidate comparisons:", fingerprint_comparisons)

    print("\nFINGERPRINT COLLISIONS")
    print("-" * 50)

    for first, second in collisions:
        print(f"'{first}' and '{second}'")
        print("Same fingerprint:", fingerprint(first))
        print("But exact text is different.")

    print("\nCORRECTNESS CHECK")
    print("-" * 50)

    if set(naive_duplicates) == set(fingerprint_duplicates):
        print("PASS: Both methods found the same duplicates.")
    else:
        print("FAIL: Duplicate results do not match.")

    print("\nCOMPLEXITY")
    print("-" * 50)
    print("Naive pairwise comparisons: O(n^2)")
    print("Fingerprint grouping: expected O(n) grouping")
    print("Exact verification: depends on bucket sizes")


if __name__ == "__main__":
    main()
