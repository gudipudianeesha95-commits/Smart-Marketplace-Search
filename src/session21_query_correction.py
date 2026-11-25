
"""
SESSION 21: SEARCH QUERY CORRECTION

Uses Levenshtein Distance to correct misspelled search words.
"""

# ---------------------------------------------------------
# PRODUCT SEARCH VOCABULARY
# ---------------------------------------------------------

VOCABULARY = {
    "wireless",
    "wired",
    "bluetooth",
    "headphones",
    "headset",
    "speaker",
    "earbuds",
    "gaming",
    "mouse",
    "laptop",
    "backpack",
    "smart",
    "watch",
    "portable",
    "noise",
    "cancelling",
    "microphone",
    "charging",
    "case",
}


# ---------------------------------------------------------
# LEVENSHTEIN DISTANCE
# ---------------------------------------------------------

def levenshtein_distance(word1: str, word2: str) -> int:
    """
    Calculate minimum edits needed to convert word1 to word2.

    Allowed operations:
    1. Insertion
    2. Deletion
    3. Substitution
    """

    word1 = word1.lower()
    word2 = word2.lower()

    rows = len(word1) + 1
    cols = len(word2) + 1

    dp = [
        [0 for _ in range(cols)]
        for _ in range(rows)
    ]

    # Convert empty string to word1
    for i in range(rows):
        dp[i][0] = i

    # Convert empty string to word2
    for j in range(cols):
        dp[0][j] = j

    # Fill the DP table
    for i in range(1, rows):
        for j in range(1, cols):

            if word1[i - 1] == word2[j - 1]:
                cost = 0
            else:
                cost = 1

            insertion = dp[i][j - 1] + 1
            deletion = dp[i - 1][j] + 1
            substitution = dp[i - 1][j - 1] + cost

            dp[i][j] = min(
                insertion,
                deletion,
                substitution,
            )

    return dp[-1][-1]


# ---------------------------------------------------------
# FIND BEST CORRECTION
# ---------------------------------------------------------

def correct_word(
    word: str,
    vocabulary: set[str],
    max_distance: int = 2,
) -> str:

    word = word.lower()

    # Already correct
    if word in vocabulary:
        return word

    best_word = word
    best_distance = max_distance + 1

    for candidate in vocabulary:

        distance = levenshtein_distance(
            word,
            candidate,
        )

        if distance < best_distance:
            best_distance = distance
            best_word = candidate

        elif distance == best_distance:
            # Deterministic tie-breaking
            best_word = min(best_word, candidate)

    if best_distance <= max_distance:
        return best_word

    return word


# ---------------------------------------------------------
# CORRECT COMPLETE QUERY
# ---------------------------------------------------------

def correct_query(query: str) -> str:

    words = query.lower().split()

    corrected_words = []

    for word in words:
        corrected = correct_word(
            word,
            VOCABULARY,
        )

        corrected_words.append(corrected)

    return " ".join(corrected_words)


# ---------------------------------------------------------
# TESTS
# ---------------------------------------------------------

def main():

    print("=" * 65)
    print("SESSION 21: SEARCH QUERY CORRECTION")
    print("=" * 65)

    test_queries = [
        "headphons",
        "wireles",
        "bluetooh",
        "speker",
        "wireless headphons",
        "gaming mous",
        "unknownword",
    ]

    print("\nQuery Correction Results")
    print("-" * 65)

    for query in test_queries:

        corrected = correct_query(query)

        print(f"Original query: {query}")
        print(f"Corrected query: {corrected}")
        print()

    # -----------------------------------------------------
    # VERIFICATION
    # -----------------------------------------------------

    print("=" * 65)
    print("SESSION 21: CORRECTION TESTS")
    print("=" * 65)

    tests = [
        ("headphons", "headphones"),
        ("wireles", "wireless"),
        ("bluetooh", "bluetooth"),
        ("speker", "speaker"),
        ("wireless headphons", "wireless headphones"),
        ("gaming mous", "gaming mouse"),
    ]

    passed = 0

    for original, expected in tests:

        observed = correct_query(original)

        success = observed == expected

        print(f"\nInput: {original}")
        print(f"Expected: {expected}")
        print(f"Observed: {observed}")
        print(f"Passed: {success}")

        if success:
            passed += 1

    print("\n" + "-" * 65)
    print(f"Tests passed: {passed}/{len(tests)}")

    print(
        "Unknown word preserved:",
        correct_query("unknownword") == "unknownword",
    )

    print("\nSession 21 completed.")


if __name__ == "__main__":
    main()
