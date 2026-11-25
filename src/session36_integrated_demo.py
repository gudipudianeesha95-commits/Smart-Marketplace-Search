
"""
SESSION 36: INTEGRATED DEMONSTRATION AND ENGINEERING REVIEW

Uses the existing Session 35 product and retrieval fixtures.
No previous session files are modified.

Demonstrates:
1. Catalogue import and duplicate handling
2. Stock update and catalogue version history
3. Filtered hybrid search
4. Search-event replay and analytics
5. Frozen retrieval evaluation
6. Baseline, lexical, vector, hybrid and reranked comparison
7. Expected versus observed acceptance checks

This is a local educational simulation.
"""

from copy import deepcopy
from pathlib import Path
from time import perf_counter_ns
import json
import math

# Reuse the existing Session 35 fixture.
from session35_distributed_retrieval import (
    PRODUCTS,
    VECTOR_CANDIDATES,
    RERANKER_SCORES,
    RELEVANCE_JUDGMENTS,
)

# Reuse the existing Session 23 analytics function.
from session23_search_analytics import analyze_searches


OUTPUT_DIR = Path("results")
REPORT_DIR = Path("reports")

OUTPUT_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(exist_ok=True)


# ------------------------------------------------------------
# 1. CATALOGUE IMPORT AND DUPLICATE HANDLING
# ------------------------------------------------------------

print("=" * 70)
print("SESSION 36: INTEGRATED DEMONSTRATION")
print("=" * 70)

catalogue = {}

duplicate_count = 0

for product in PRODUCTS:

    product_id = product["product_id"]

    if product_id in catalogue:
        duplicate_count += 1
        continue

    record = deepcopy(product)

    # Session 36 stock fixture.
    # Stock is added to the existing Session 35 catalogue records.
    record["stock"] = 10

    catalogue[product_id] = record

print("\n1. CATALOGUE IMPORT")
print("-" * 70)

print("Imported product records:", len(catalogue))
print("Duplicate records skipped:", duplicate_count)


# Import one duplicate product to verify duplicate handling.
duplicate_record = deepcopy(PRODUCTS[0])
duplicate_id = duplicate_record["product_id"]

if duplicate_id in catalogue:
    duplicate_count += 1
else:
    catalogue[duplicate_id] = duplicate_record

print("After duplicate import:", len(catalogue), "unique products")
print("Duplicate count:", duplicate_count)


# ------------------------------------------------------------
# 2. CATALOGUE VERSION AND STOCK UPDATE
# ------------------------------------------------------------

catalogue_versions = {}

# Version 1 is the original imported catalogue.
catalogue_versions[1] = deepcopy(catalogue)

current_version = 1

print("\n2. STOCK UPDATE AND VERSION HISTORY")
print("-" * 70)

product_id = "P101"

old_stock = catalogue[product_id]["stock"]

catalogue[product_id]["stock"] = 7

current_version += 1

catalogue_versions[current_version] = deepcopy(catalogue)

print("Product:", product_id)
print("Old stock:", old_stock)
print("Updated stock:", catalogue[product_id]["stock"])
print("Current catalogue version:", current_version)


# Query an older catalogue version.
old_version_product = catalogue_versions[1][product_id]

print("\nOld-version query:")
print("Version 1 stock:", old_version_product["stock"])
print("Current version stock:", catalogue[product_id]["stock"])


# ------------------------------------------------------------
# 3. SEARCH RANKING METHODS
# ------------------------------------------------------------

def product_text(product):
    return (
        product["name"]
        + " "
        + product["category"]
        + " "
        + product["description"]
    ).lower()


def baseline_search(query, products):
    """
    Baseline: linear scan.
    Return products containing every query term,
    preserving catalogue order.
    """

    terms = query.lower().split()

    if not terms:
        return []

    results = []

    for product in products:
        text = product_text(product)

        if all(term in text for term in terms):
            results.append(product["product_id"])

    return results


def lexical_search(query, products):
    """
    Simple lexical ranking by query-term frequency.
    This is an integration comparison, not a replacement
    for the completed Session 32 BM25 implementation.
    """

    terms = query.lower().split()

    scored = []

    for product in products:
        text = product_text(product)

        score = sum(text.count(term) for term in terms)

        if score > 0:
            scored.append(
                (product["product_id"], score)
            )

    scored.sort(
        key=lambda item: (-item[1], item[0])
    )

    return [
        product_id
        for product_id, score in scored
    ]


def vector_search(query):
    """Reuse the existing Session 35 vector ranking fixture."""

    return list(
        VECTOR_CANDIDATES.get(query.lower(), [])
    )


def reciprocal_rank_fusion(rankings, k=60):
    """Combine ranked lists using RRF."""

    scores = {}

    for ranking in rankings:

        for rank, product_id in enumerate(
            ranking,
            start=1,
        ):
            scores[product_id] = (
                scores.get(product_id, 0.0)
                + 1.0 / (k + rank)
            )

    return sorted(
        scores.items(),
        key=lambda item: (-item[1], item[0]),
    )


def hybrid_search(query, products):
    lexical = lexical_search(query, products)
    vector = vector_search(query)

    fused = reciprocal_rank_fusion(
        [lexical, vector]
    )

    return [
        product_id
        for product_id, score in fused
    ]


def reranked_search(query, products):
    """
    Rerank the bounded hybrid candidate list using
    the supplied Session 35 tutorial scores.

    These scores are not generated by a trained model.
    """

    candidates = hybrid_search(query, products)[:5]

    scored = []

    for position, product_id in enumerate(candidates):

        score = RERANKER_SCORES.get(
            product_id,
            0.0,
        )

        scored.append(
            (product_id, score, position)
        )

    scored.sort(
        key=lambda item: (
            -item[1],
            item[2],
        )
    )

    return [
        product_id
        for product_id, score, position in scored
    ]


# ------------------------------------------------------------
# 4. FILTERED HYBRID SEARCH
# ------------------------------------------------------------

print("\n3. FILTERED HYBRID SEARCH")
print("-" * 70)

query = "wireless headphones"

hybrid_results = hybrid_search(
    query,
    list(catalogue.values()),
)

filtered_results = []

for product_id in hybrid_results:

    product = catalogue[product_id]

    # Category filter
    if product["category"].lower() != "electronics":
        continue

    # Maximum price filter
    if product["price"] > 2500:
        continue

    # Stock filter
    if product["stock"] <= 0:
        continue

    filtered_results.append(product_id)

print("Query:", query)
print("Category: Electronics")
print("Maximum price: Rs. 2500")
print("In-stock only: True")
print("Filtered hybrid results:", filtered_results)


# ------------------------------------------------------------
# 5. EVENT REPLAY AND SEARCH ANALYTICS
# ------------------------------------------------------------

print("\n4. EVENT REPLAY AND ANALYTICS")
print("-" * 70)

events = [
    {
        "event_type": "search",
        "query": "wireless headphones",
        "category": "Electronics",
        "results": len(filtered_results),
    },
    {
        "event_type": "search",
        "query": "bluetooth earbuds",
        "category": "Electronics",
        "results": len(vector_search("bluetooth earbuds")),
    },
    {
        "event_type": "search",
        "query": "gaming headset",
        "category": "Electronics",
        "results": len(vector_search("gaming headset")),
    },
    {
        "event_type": "search",
        "query": "unknown product",
        "category": "Unknown",
        "results": 0,
    },
]

replayed_search_logs = []

for event in events:

    if event["event_type"] == "search":

        replayed_search_logs.append(
            {
                "query": event["query"],
                "category": event["category"],
                "results": event["results"],
            }
        )

analytics = analyze_searches(
    replayed_search_logs
)

print("Replayed search events:", len(replayed_search_logs))
print("Total searches:", analytics["total_searches"])
print("Unique queries:", analytics["unique_queries"])
print("Successful searches:", analytics["successful_searches"])
print("Zero-result searches:", analytics["zero_result_searches"])
print(f"Success rate: {analytics['success_rate']:.2f}%")
print(f"Zero-result rate: {analytics['zero_result_rate']:.2f}%")


# ------------------------------------------------------------
# 6. FROZEN EVALUATION METRICS
# ------------------------------------------------------------

def reciprocal_rank_at_k(ranking, relevance, k=5):

    for rank, product_id in enumerate(
        ranking[:k],
        start=1,
    ):

        if relevance.get(product_id, 0) > 0:
            return 1.0 / rank

    return 0.0


def ndcg_at_k(ranking, relevance, k=5):

    def dcg(items):

        score = 0.0

        for rank, product_id in enumerate(
            items[:k],
            start=1,
        ):

            rel = relevance.get(product_id, 0)

            gain = (2 ** rel) - 1

            score += gain / math.log2(rank + 1)

        return score

    actual = dcg(ranking)

    ideal_ranking = sorted(
        relevance,
        key=lambda product_id: (
            -relevance[product_id],
            product_id,
        ),
    )

    ideal = dcg(ideal_ranking)

    if ideal == 0:
        return 0.0

    return actual / ideal


def evaluate_method(method, queries):

    all_mrr = []
    all_ndcg = []
    latency_values = []

    for query in queries:

        start = perf_counter_ns()

        ranking = method(
            query,
            list(catalogue.values()),
        )

        elapsed_ms = (
            perf_counter_ns() - start
        ) / 1_000_000

        latency_values.append(elapsed_ms)

        relevance = RELEVANCE_JUDGMENTS.get(
            query,
            {},
        )

        all_mrr.append(
            reciprocal_rank_at_k(
                ranking,
                relevance,
            )
        )

        all_ndcg.append(
            ndcg_at_k(
                ranking,
                relevance,
            )
        )

    return {
        "mean_mrr_at_5": (
            sum(all_mrr) / len(all_mrr)
            if all_mrr else 0.0
        ),
        "mean_ndcg_at_5": (
            sum(all_ndcg) / len(all_ndcg)
            if all_ndcg else 0.0
        ),
        "average_latency_ms": (
            sum(latency_values) / len(latency_values)
            if latency_values else 0.0
        ),
    }


# ------------------------------------------------------------
# 7. COMPARE RETRIEVAL VARIANTS
# ------------------------------------------------------------

print("\n5. FROZEN RETRIEVAL EVALUATION")
print("-" * 70)

# Reuse the fixed query set and relevance labels from Session 35.
frozen_queries = list(RELEVANCE_JUDGMENTS.keys())

methods = {
    "baseline": baseline_search,
    "lexical": lexical_search,
    "vector": lambda query, products: vector_search(query),
    "hybrid": hybrid_search,
    "reranked": reranked_search,
}

evaluation_results = {}

for method_name, method in methods.items():

    result = evaluate_method(
        method,
        frozen_queries,
    )

    evaluation_results[method_name] = result

    print(
        f"{method_name:12} "
        f"MRR@5={result['mean_mrr_at_5']:.3f} "
        f"NDCG@5={result['mean_ndcg_at_5']:.3f} "
        f"Latency={result['average_latency_ms']:.3f} ms"
    )


# ------------------------------------------------------------
# 8. ACCEPTANCE CHECKS
# ------------------------------------------------------------

print("\n6. ACCEPTANCE CHECKS")
print("-" * 70)

checks = {
    "Catalogue imported": len(catalogue) == len(PRODUCTS),
    "Duplicate import skipped": duplicate_count >= 1,
    "Stock update applied": catalogue["P101"]["stock"] == 7,
    "Old version preserved": old_version_product["stock"] == 10,
    "Filtered search respects category and price": all(
        catalogue[product_id]["category"].lower() == "electronics"
        and catalogue[product_id]["price"] <= 2500
        for product_id in filtered_results
    ),
    "Event replay completed": len(replayed_search_logs) == 4,
    "All retrieval variants evaluated": len(evaluation_results) == 5,
}

for name, passed in checks.items():

    print(
        f"{name}: "
        f"{'PASS' if passed else 'FAIL'}"
    )

passed_count = sum(checks.values())
total_count = len(checks)

print(f"\nAcceptance checks: {passed_count}/{total_count}")


# ------------------------------------------------------------
# 9. SAVE SESSION 36 REPORT
# ------------------------------------------------------------

report = {
    "session": 36,
    "title": "Integrated Demonstration and Engineering Review",
    "fixture_source": "Session 35 existing educational fixture",
    "frozen_queries": frozen_queries,
    "catalogue": {
        "unique_products": len(catalogue),
        "duplicate_records_skipped": duplicate_count,
        "catalogue_version": current_version,
        "old_version_stock_P101": old_version_product["stock"],
        "current_stock_P101": catalogue["P101"]["stock"],
    },
    "filtered_hybrid_results": filtered_results,
    "analytics": {
        "total_searches": analytics["total_searches"],
        "unique_queries": analytics["unique_queries"],
        "successful_searches": analytics["successful_searches"],
        "zero_result_searches": analytics["zero_result_searches"],
        "success_rate": analytics["success_rate"],
        "zero_result_rate": analytics["zero_result_rate"],
    },
    "evaluation": evaluation_results,
    "acceptance_checks": checks,
    "acceptance_passed": passed_count,
    "acceptance_total": total_count,
    "limitations": [
        "This is a local educational simulation.",
        "The frozen queries and relevance labels are reused from Session 35.",
        "The evaluation fixture is small and is not an independent production held-out dataset.",
        "Reranker scores are supplied tutorial scores, not scores from a trained cross-encoder.",
        "Latency is measured locally and is not a production benchmark.",
        "Event replay uses a small in-memory event fixture.",
    ],
}

json_path = OUTPUT_DIR / "session36_integrated_report.json"

with json_path.open("w", encoding="utf-8") as file:
    json.dump(
        report,
        file,
        indent=4,
    )


markdown_report = f"""# Session 36: Integrated Demonstration and Engineering Review

## Input Fixture

- Product source: Session 35 existing catalogue
- Product count: {len(catalogue)}
- Frozen queries: {", ".join(frozen_queries)}
- Catalogue version after stock update: {current_version}

## Expected vs Observed

| Acceptance check | Observed |
|---|---|
| Catalogue imported | {"PASS" if checks["Catalogue imported"] else "FAIL"} |
| Duplicate import skipped | {"PASS" if checks["Duplicate import skipped"] else "FAIL"} |
| Stock update applied | {"PASS" if checks["Stock update applied"] else "FAIL"} |
| Old version preserved | {"PASS" if checks["Old version preserved"] else "FAIL"} |
| Filtered search valid | {"PASS" if checks["Filtered search respects category and price"] else "FAIL"} |
| Event replay completed | {"PASS" if checks["Event replay completed"] else "FAIL"} |
| Retrieval variants evaluated | {"PASS" if checks["All retrieval variants evaluated"] else "FAIL"} |

Acceptance checks: **{passed_count}/{total_count}**

## Catalogue and Version Trace

- P101 stock at version 1: {old_version_product["stock"]}
- P101 stock at current version: {catalogue["P101"]["stock"]}
- Duplicate records skipped: {duplicate_count}

## Filtered Hybrid Search

Query: `wireless headphones`

Filters:
- Category: Electronics
- Maximum price: Rs. 2500
- In stock: Yes

Observed product IDs: {filtered_results}

## Search Analytics

- Total searches: {analytics["total_searches"]}
- Unique queries: {analytics["unique_queries"]}
- Successful searches: {analytics["successful_searches"]}
- Zero-result searches: {analytics["zero_result_searches"]}
- Success rate: {analytics["success_rate"]:.2f}%
- Zero-result rate: {analytics["zero_result_rate"]:.2f}%

## Frozen Evaluation

| Method | MRR@5 | NDCG@5 | Average latency (ms) |
|---|---:|---:|---:|
"""

for name, result in evaluation_results.items():

    markdown_report += (
        f"| {name} | "
        f"{result['mean_mrr_at_5']:.3f} | "
        f"{result['mean_ndcg_at_5']:.3f} | "
        f"{result['average_latency_ms']:.3f} |\\n"
    )

markdown_report += """
## Individual Explanation

The integrated demonstration connects catalogue ingestion, duplicate handling,
versioned stock updates, filtered hybrid retrieval, search-event replay,
analytics and retrieval evaluation.

The baseline provides a simple reference. Lexical retrieval uses text matching.
Vector retrieval reuses the Session 35 ranking fixture. Hybrid retrieval combines
lexical and vector rankings with Reciprocal Rank Fusion. Reranking uses the
provided tutorial scores on a bounded candidate list.

## Limitations

- Local educational simulation; no real distributed servers.
- Small frozen query set reused from Session 35.
- Not an independent production held-out benchmark.
- Supplied reranker scores; no trained cross-encoder.
- Local latency values are illustrative.
- Event replay uses an in-memory fixture.
"""

md_path = REPORT_DIR / "L36_T36_integrated_demo.md"

md_path.write_text(
    markdown_report,
    encoding="utf-8",
)

print("\n7. REPORTS SAVED")
print("-" * 70)

print(json_path)
print(md_path)

print("\nSession 36 integration demonstration completed.")
