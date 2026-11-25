
import math
import re
from dataclasses import dataclass


print("=" * 65)
print("SESSION 32: BM25 AND QUERY PROCESSING")
print("=" * 65)


# --------------------------------------------------
# 1. PRODUCT DATA
# --------------------------------------------------

@dataclass
class Product:
    product_id: str
    name: str
    category: str
    price: float


products = [
    Product("P101", "Wireless Bluetooth Headphones", "Audio", 2500),
    Product("P102", "Wired Headphones", "Audio", 1200),
    Product("P103", "Bluetooth Speaker", "Audio", 1800),
    Product("P104", "Gaming Mouse", "Electronics", 900),
    Product("P105", "Laptop Backpack", "Bags", 1500),
    Product("P106", "Smart Watch", "Wearables", 3200),
    Product("P107", "USB Headset", "Audio", 700),
    Product("P108", "Wireless Earbuds", "Audio", 2000),
]


# --------------------------------------------------
# 2. TOKENIZATION
# --------------------------------------------------

def tokenize(text):
    """Convert text into lowercase word tokens."""
    return re.findall(r"[a-z0-9]+", text.lower())


print("\nTokenization Example")
print("-" * 65)

example_text = "Wireless Bluetooth Headphones!"
print("Original:", example_text)
print("Tokens:", tokenize(example_text))


# --------------------------------------------------
# 3. SIMPLE STEMMING / LEMMATIZATION
# --------------------------------------------------


def simple_stem(word):
    """
    A small educational suffix-removal example.
    This is not a full linguistic stemmer.
    """

    if len(word) > 5 and word.endswith("ing"):
        return word[:-3]

    if len(word) > 4 and word.endswith("ed"):
        return word[:-2]

    # Do not remove the final s from words ending in ss.
    if len(word) > 4 and word.endswith("s") and not word.endswith("ss"):
        return word[:-1]

    return word



def normalize_tokens(text):
    return [simple_stem(word) for word in tokenize(text)]


print("\nSimple Stemming Example")
print("-" * 65)

for word in ["headphones", "wireless", "running", "played"]:
    print(f"{word:15} -> {simple_stem(word)}")


print("\nNormalization Limitation")
print("-" * 65)
print("Simple suffix removal can produce incorrect word forms.")
print("Example: 'universe' may become 'univers' if rules are too broad.")
print("A production system should use a tested stemmer or lemmatizer.")


# --------------------------------------------------
# 4. CONTROLLED SYNONYMS
# --------------------------------------------------

synonyms = {
    "headphone": ["headset"],
    "headset": ["headphone"],
    "earbud": ["earphone"],
    "earphone": ["earbud"],
}   

def expand_query(query, use_synonyms=False):
    words = normalize_tokens(query)

    if not use_synonyms:
        return words

    expanded = list(words)

    for word in words:
        for synonym in synonyms.get(word, []):
            expanded.append(simple_stem(synonym))

    # Remove duplicates while preserving order.
    return list(dict.fromkeys(expanded))


print("\nControlled Synonym Example")
print("-" * 65)

print("Original query:", "headphones")
print("Without synonyms:", expand_query("headphones"))
print("With synonyms:", expand_query("headphones", True))

print("\nSynonym Failure Mode")
print("-" * 65)
print("A synonym may retrieve a product that is not truly equivalent.")
print("For example, headset and headphones may have different features.")
print("Synonyms must be curated and evaluated.")


# --------------------------------------------------
# 5. DOCUMENT PREPARATION
# --------------------------------------------------

documents = {}

for product in products:
    # Text ranking uses product name.
    documents[product.product_id] = normalize_tokens(product.name)


document_lengths = {
    product_id: len(words)
    for product_id, words in documents.items()
}

N = len(documents)

average_document_length = (
    sum(document_lengths.values()) / N
)


# --------------------------------------------------
# 6. BM25 FORMULA
# --------------------------------------------------

# BM25:
#
# score(D, Q) = sum over query terms:
#
# IDF(q) *
# [ tf(q,D) * (k1 + 1) ] /
# [ tf(q,D) + k1 * (1 - b + b * |D| / avgdl) ]
#
# IDF(q) = ln(1 + (N - df(q) + 0.5) / (df(q) + 0.5))


K1 = 1.5
B = 0.75


def document_frequency(term):
    count = 0

    for words in documents.values():
        if term in words:
            count += 1

    return count


def calculate_idf(term):
    df = document_frequency(term)

    return math.log(
        1 + (N - df + 0.5) / (df + 0.5)
    )


def bm25_score(query, product_id, use_synonyms=False):
    query_terms = expand_query(query, use_synonyms)

    document_words = documents[product_id]
    document_length = len(document_words)

    score = 0.0

    for term in query_terms:
        tf = document_words.count(term)

        if tf == 0:
            continue

        idf = calculate_idf(term)

        length_normalization = (
            1 - B
            + B * document_length / average_document_length
        )

        tf_component = (
            tf * (K1 + 1)
            / (tf + K1 * length_normalization)
        )

        score += idf * tf_component

    return score


# --------------------------------------------------
# 7. BM25 SEARCH
# --------------------------------------------------

def bm25_search(
    query,
    category=None,
    max_price=None,
    use_synonyms=False,
):
    query_terms = expand_query(query, use_synonyms)

    if not query_terms:
        return []

    ranked_results = []

    for product in products:

        # Structured filters are applied separately
        # from the BM25 text score.

        if category is not None:
            if product.category.lower() != category.lower():
                continue

        if max_price is not None:
            if product.price > max_price:
                continue

        score = bm25_score(
            query,
            product.product_id,
            use_synonyms,
        )

        if score > 0:
            ranked_results.append((product, score))

    ranked_results.sort(
        key=lambda item: (-item[1], item[0].product_id)
    )

    return ranked_results


# --------------------------------------------------
# 8. MANUAL BM25 SCORE EXAMPLE
# --------------------------------------------------

print("\nManual BM25 Score Example")
print("-" * 65)

query_term = simple_stem("wireless")
product_id = "P101"

tf = documents[product_id].count(query_term)
df = document_frequency(query_term)
doc_length = document_lengths[product_id]

idf = calculate_idf(query_term)

length_normalization = (
    1 - B
    + B * doc_length / average_document_length
)

tf_component = (
    tf * (K1 + 1)
    / (tf + K1 * length_normalization)
)

manual_score = idf * tf_component

program_score = bm25_score(
    query_term,
    product_id,
)

print("Query term:", query_term)
print("Product:", product_id)
print("Total documents N:", N)
print("Document frequency df:", df)
print("Term frequency tf:", tf)
print("Document length:", doc_length)
print(f"Average document length: {average_document_length:.4f}")
print(f"IDF: {idf:.6f}")
print(f"TF component: {tf_component:.6f}")
print(f"Manual BM25 score: {manual_score:.6f}")
print(f"Program BM25 score: {program_score:.6f}")


# --------------------------------------------------
# 9. RANKED SEARCH EXAMPLES
# --------------------------------------------------

def display_results(
    query,
    category=None,
    max_price=None,
    use_synonyms=False,
):
    results = bm25_search(
        query,
        category=category,
        max_price=max_price,
        use_synonyms=use_synonyms,
    )

    print(f"\nQuery: {query}")

    if category is not None:
        print("Category filter:", category)

    if max_price is not None:
        print("Maximum price:", max_price)

    print("-" * 65)

    if not results:
        print("No matching products.")
        return

    for rank, (product, score) in enumerate(results, start=1):
        print(
            f"{rank}. {product.product_id} | "
            f"{product.name} | "
            f"Category: {product.category} | "
            f"Price: Rs.{product.price:.0f} | "
            f"BM25: {score:.6f}"
        )


print("\nRanked Search Examples")
print("-" * 65)

display_results("wireless")
display_results("headphones")
display_results("wireless headphones")

# Structured category and price filters
display_results(
    "headphones",
    category="Audio",
    max_price=2000,
)


# --------------------------------------------------
# 10. FIXTURE TESTS
# --------------------------------------------------

print("\nFixture Tests")
print("-" * 65)

tests = [
    (
        "Tokenization converts to lowercase",
        tokenize("WIRELESS Headphones") ==
        ["wireless", "headphones"],
    ),
    (
        "Simple stemming handles plural s",
        simple_stem("headphones") == "headphone",
    ),
    (
        "Synonym expansion adds controlled synonym",
        "headset" in expand_query("headphones", True),
    ),
    (
        "BM25 score is positive for matching term",
        bm25_score("wireless", "P101") > 0,
    ),
    (
        "BM25 score is zero for non-matching term",
        bm25_score("backpack", "P101") == 0,
    ),
    (
        "Manual and program BM25 scores match",
        math.isclose(
            manual_score,
            program_score,
            rel_tol=1e-9,
        ),
    ),
    (
        "Category filter returns Audio products only",
        all(
            product.category == "Audio"
            for product, score in bm25_search(
                "headphones",
                category="Audio",
            )
        ),
    ),
    (
        "Price filter excludes expensive products",
        all(
            product.price <= 2000
            for product, score in bm25_search(
                "headphones",
                max_price=2000,
            )
        ),
    ),
]

passed = 0

for test_name, success in tests:
    print(f"{test_name}: {success}")

    if success:
        passed += 1

print(f"\nTests passed: {passed}/{len(tests)}")

assert passed == len(tests)

print("\nOfficial Plan Session 32 implementation completed.")
