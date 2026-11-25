
# ============================================================
# SESSION 10: SUFFIX AUTOMATON WITH REUSABLE SEARCH INDEX
# Smart Marketplace Search and Real Time Analytics System
# ============================================================

import csv
from pathlib import Path


# ------------------------------------------------------------
# STEP 1: STATE CLASS
# ------------------------------------------------------------

class State:
    def __init__(self):
        self.length = 0
        self.link = -1
        self.transitions = {}


# ------------------------------------------------------------
# STEP 2: BUILD SUFFIX AUTOMATON
# ------------------------------------------------------------

def build_suffix_automaton(text):
    states = [State()]

    last = 0
    clone_count = 0

    for character in text:
        current = len(states)
        states.append(State())

        states[current].length = states[last].length + 1

        p = last

        while p != -1 and character not in states[p].transitions:
            states[p].transitions[character] = current
            p = states[p].link

        if p == -1:
            states[current].link = 0

        else:
            q = states[p].transitions[character]

            if states[p].length + 1 == states[q].length:
                states[current].link = q

            else:
                clone = len(states)
                clone_count += 1

                states.append(State())

                states[clone].length = states[p].length + 1
                states[clone].link = states[q].link

                states[clone].transitions = (
                    states[q].transitions.copy()
                )

                while (
                    p != -1
                    and states[p].transitions.get(character) == q
                ):
                    states[p].transitions[character] = clone
                    p = states[p].link

                states[q].link = clone
                states[current].link = clone

        last = current

    return states, clone_count


# ------------------------------------------------------------
# STEP 3: SEARCH PATTERN IN AUTOMATON
# ------------------------------------------------------------

def contains_pattern(states, pattern):
    if pattern == "":
        return False

    current = 0

    for character in pattern:
        if character not in states[current].transitions:
            return False

        current = states[current].transitions[character]

    return True


# ------------------------------------------------------------
# STEP 4: READ SESSION 9 FIXTURE
# ------------------------------------------------------------

def read_documents():
    project_root = Path(__file__).resolve().parent.parent

    fixture_path = (
        project_root
        / "data"
        / "session9_text_fixture.txt"
    )

    with open(fixture_path, "r", encoding="utf-8") as file:
        documents = [
            line.strip()
            for line in file
            if line.strip()
        ]

    return documents


# ------------------------------------------------------------
# STEP 5: READ MARKETPLACE PRODUCTS
# ------------------------------------------------------------

def read_products():
    project_root = Path(__file__).resolve().parent.parent

    csv_path = project_root / "data" / "products.csv"

    with open(
        csv_path,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:
        reader = csv.DictReader(file)
        products = list(reader)

    return products


# ------------------------------------------------------------
# STEP 6: DIRECT PRODUCT SEARCH
# ------------------------------------------------------------

def direct_product_search(products, pattern):
    pattern = pattern.lower()

    matching_ids = []

    for product in products:
        description = product["description"].lower()

        if pattern in description:
            matching_ids.append(product["product_id"])

    return matching_ids


# ------------------------------------------------------------
# STEP 7: BUILD REUSABLE MARKETPLACE INDEX
# ------------------------------------------------------------

def build_marketplace_index(products):
    search_index = []

    total_states = 0
    total_clones = 0

    for product in products:
        product_id = product["product_id"]

        description = product["description"].lower()

        states, clone_count = build_suffix_automaton(
            description
        )

        # Store product ID and its automaton
        search_index.append(
            (product_id, states)
        )

        total_states += len(states)
        total_clones += clone_count

    return search_index, total_states, total_clones


# ------------------------------------------------------------
# STEP 8: SEARCH USING REUSABLE INDEX
# ------------------------------------------------------------

def suffix_automaton_product_search(search_index, pattern):
    pattern = pattern.lower()

    matching_ids = []

    for product_id, states in search_index:

        if contains_pattern(states, pattern):
            matching_ids.append(product_id)

    return matching_ids


# ------------------------------------------------------------
# STEP 9: TEST SESSION 9 FIXTURE
# ------------------------------------------------------------

def run_fixture_tests():
    documents = read_documents()

    patterns = ["ana", "band", "xyz"]

    expected_results = {
        "banana": {
            "ana": True,
            "band": False,
            "xyz": False,
        },
        "bandana": {
            "ana": True,
            "band": True,
            "xyz": False,
        },
    }

    print("\n" + "=" * 60)
    print("SESSION 10: FIXTURE TESTS")
    print("=" * 60)

    all_passed = True

    for document in documents:
        states, clone_count = build_suffix_automaton(
            document
        )

        print("\nDocument:", document)
        print("Number of states:", len(states))
        print("Number of clones:", clone_count)

        for pattern in patterns:
            observed = contains_pattern(states, pattern)

            expected = expected_results[document][pattern]

            correct = observed == expected

            if not correct:
                all_passed = False

            print(
                f"Pattern: {pattern} | "
                f"Expected: {expected} | "
                f"Observed: {observed} | "
                f"Correct: {correct}"
            )

    print("\nFixture Tests Passed:", all_passed)

    return all_passed


# ------------------------------------------------------------
# STEP 10: TEST MARKETPLACE SEARCH
# ------------------------------------------------------------

def run_marketplace_tests():
    products = read_products()

    patterns = [
        "laptop",
        "programming",
        "coding",
        "xyz",
    ]

    print("\n" + "=" * 60)
    print("SESSION 10: MARKETPLACE SEARCH")
    print("=" * 60)

    print("Products loaded:", len(products))

    # Build the index only once
    print("\nBuilding reusable search index...")

    search_index, total_states, total_clones = (
        build_marketplace_index(products)
    )

    print("Search index built successfully.")
    print("Indexed products:", len(search_index))
    print("Total states:", total_states)
    print("Total clones:", total_clones)

    all_passed = True

    # Reuse the same index for every pattern
    for pattern in patterns:
        print("\n" + "-" * 60)
        print("Search Pattern:", pattern)

        direct_results = direct_product_search(
            products,
            pattern
        )

        automaton_results = (
            suffix_automaton_product_search(
                search_index,
                pattern
            )
        )

        correct = direct_results == automaton_results

        if not correct:
            all_passed = False

        print("Direct Search Results:", direct_results)

        print(
            "Suffix Automaton Results:",
            automaton_results
        )

        print("Correctness:", correct)

    print("\n" + "=" * 60)

    if all_passed:
        print("Marketplace Tests: ALL PASSED")
    else:
        print("Marketplace Tests: SOME FAILED")

    print("=" * 60)

    return all_passed


# ------------------------------------------------------------
# STEP 11: MAIN PROGRAM
# ------------------------------------------------------------

def main():
    print("=" * 60)
    print("SESSION 10: REUSABLE SUFFIX AUTOMATON")
    print("=" * 60)

    fixture_passed = run_fixture_tests()

    marketplace_passed = run_marketplace_tests()

    print("\n" + "=" * 60)

    if fixture_passed and marketplace_passed:
        print("OVERALL RESULT: ALL TESTS PASSED")
    else:
        print("OVERALL RESULT: SOME TESTS FAILED")

    print("=" * 60)


# ------------------------------------------------------------
# PROGRAM ENTRY POINT
# ------------------------------------------------------------

if __name__ == "__main__":
    main()
