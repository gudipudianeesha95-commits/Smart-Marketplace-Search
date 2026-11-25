
"""
SESSION 35: DISTRIBUTED RETRIEVAL AND EVALUATION DESIGN

Official AEDS project session:
- Shard partitioning and replicas
- Fan-out retrieval
- Result merging
- MRR and NDCG evaluation
- Randomized A/B experiment design
- End-to-end timing

This is a local educational simulation.
It does not create real distributed servers.
"""

from pathlib import Path
from collections import defaultdict
from time import perf_counter
import math
import random


# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

NUMBER_OF_SHARDS = 3
REPLICAS_PER_SHARD = 2

RRF_K = 60
CANDIDATE_DEPTH = 5

DEMO_QUERY = "wireless headphones"

RANDOM_SEED = 42

OUTPUT_DIR = Path("results")
OUTPUT_DIR.mkdir(exist_ok=True)


# ============================================================
# 2. PRODUCT DATA
# ============================================================

PRODUCTS = [
    {
        "product_id": "P101",
        "name": "Wireless Bluetooth Headphones",
        "category": "Electronics",
        "price": 1999,
        "description": "Wireless headphones with Bluetooth connectivity",
    },
    {
        "product_id": "P102",
        "name": "Bluetooth Earbuds",
        "category": "Electronics",
        "price": 1499,
        "description": "Wireless earbuds with clear sound",
    },
    {
        "product_id": "P103",
        "name": "Gaming Headset",
        "category": "Electronics",
        "price": 2499,
        "description": "Gaming headset with microphone",
    },
    {
        "product_id": "P104",
        "name": "Noise Cancelling Headphones",
        "category": "Electronics",
        "price": 2999,
        "description": "Wireless noise cancelling headphones",
    },
    {
        "product_id": "P105",
        "name": "Wired Headphones",
        "category": "Electronics",
        "price": 799,
        "description": "Wired stereo headphones",
    },
    {
        "product_id": "P106",
        "name": "Bluetooth Speaker",
        "category": "Electronics",
        "price": 1299,
        "description": "Portable wireless Bluetooth speaker",
    },
    {
        "product_id": "P107",
        "name": "Premium Wireless Headphones",
        "category": "Electronics",
        "price": 3999,
        "description": "Premium wireless headphones with deep bass",
    },
    {
        "product_id": "P108",
        "name": "Wireless Noise Reduction Earphones",
        "category": "Electronics",
        "price": 1799,
        "description": "Wireless earphones with noise reduction",
    },
]

PRODUCT_MAP = {
    product["product_id"]: product
    for product in PRODUCTS
}


# ============================================================
# 3. VECTOR SEARCH FIXTURE
# ============================================================

# Illustrative vector-search rankings from previous sessions.
# These rankings are used for educational simulation.

VECTOR_CANDIDATES = {
    "wireless headphones": [
        "P108",
        "P101",
        "P104",
        "P107",
        "P102",
        "P105",
    ],
    "bluetooth earbuds": [
        "P102",
        "P108",
        "P106",
        "P101",
        "P105",
    ],
    "gaming headset": [
        "P103",
        "P101",
        "P107",
        "P104",
    ],
}


# ============================================================
# 4. RERANKER SCORES
# ============================================================

# Supplied tutorial scores from Session 34.

RERANKER_SCORES = {
    "P108": 0.96,
    "P101": 0.93,
    "P102": 0.62,
    "P107": 0.55,
    "P103": 0.20,
}


# ============================================================
# 5. RELEVANCE JUDGMENTS
# ============================================================

# Relevance labels used for evaluation.
# 0 = not relevant
# 1 = relevant
# 2 = highly relevant

RELEVANCE_JUDGMENTS = {
    "wireless headphones": {
        "P101": 2,
        "P104": 2,
        "P107": 2,
        "P108": 2,
        "P102": 1,
        "P105": 1,
        "P103": 1,
        "P106": 0,
    },
    "bluetooth earbuds": {
        "P102": 2,
        "P108": 2,
        "P101": 1,
        "P105": 1,
        "P106": 1,
    },
    "gaming headset": {
        "P103": 2,
        "P101": 1,
        "P107": 1,
        "P104": 1,
    },
}


# ============================================================
# 6. SHARD PARTITIONING
# ============================================================

def partition_products(products, number_of_shards):
    """
    Divide products into shards.

    Each product belongs to one primary shard.
    """

    shards = defaultdict(list)

    for index, product in enumerate(products):
        shard_id = index % number_of_shards

        shards[f"shard-{shard_id}"].append(
            product["product_id"]
        )

    return dict(shards)


# ============================================================
# 7. REPLICA CREATION
# ============================================================

def create_replicas(shards, replicas_per_shard):
    """
    Create simulated replicas for every shard.

    Replica 0 is the primary.
    Other replicas are secondary copies.
    """

    replicas = {}

    for shard_id, product_ids in shards.items():

        replicas[shard_id] = []

        for replica_number in range(replicas_per_shard):

            replica = {
                "replica_id": f"replica-{replica_number}",
                "role": (
                    "primary"
                    if replica_number == 0
                    else "secondary"
                ),
                "product_ids": list(product_ids),
                "available": True,
            }

            replicas[shard_id].append(replica)

    return replicas


# ============================================================
# 8. REPLICA FAILOVER
# ============================================================

def select_replica(replicas, failed_shards=None):
    """
    Select an available replica for each shard.

    If the primary is unavailable, select a secondary replica.
    """

    if failed_shards is None:
        failed_shards = set()

    selected_replicas = {}

    for shard_id, replica_list in replicas.items():

        selected = None

        for replica in replica_list:

            if (
                replica["available"]
                and not (
                    shard_id in failed_shards
                    and replica["role"] == "primary"
                )
            ):
                selected = replica
                break

        if selected is None:
            raise RuntimeError(
                f"No available replica for {shard_id}"
            )

        selected_replicas[shard_id] = selected

    return selected_replicas


# ============================================================
# 9. RECIPROCAL RANK FUSION
# ============================================================

def reciprocal_rank_fusion(rankings, k=RRF_K):
    """
    Combine multiple ranked lists using RRF.

    RRF score = sum(1 / (k + rank))
    """

    scores = defaultdict(float)

    for ranking in rankings:

        for rank, product_id in enumerate(
            ranking,
            start=1
        ):
            scores[product_id] += 1 / (k + rank)

    return sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True,
    )


# ============================================================
# 10. SHARD RETRIEVAL
# ============================================================

def retrieve_from_shard(
    query,
    shard_id,
    replica,
    candidate_depth=CANDIDATE_DEPTH,
):
    """
    Retrieve candidates from one shard.

    Simulates:
    - Local lexical ranking
    - Local vector ranking
    - Local RRF fusion
    """

    shard_product_ids = set(
        replica["product_ids"]
    )

    query_terms = query.lower().split()

    # --------------------------------------------------------
    # Lexical ranking
    # --------------------------------------------------------

    lexical_scores = []

    for product_id in shard_product_ids:

        product = PRODUCT_MAP[product_id]

        text = (
            product["name"]
            + " "
            + product["category"]
            + " "
            + product["description"]
        ).lower()

        score = sum(
            text.count(term)
            for term in query_terms
        )

        if score > 0:
            lexical_scores.append(
                (product_id, score)
            )

    lexical_scores.sort(
        key=lambda item: item[1],
        reverse=True,
    )

    lexical_ranking = [
        product_id
        for product_id, score in lexical_scores
    ]

    # --------------------------------------------------------
    # Vector ranking
    # --------------------------------------------------------

    vector_ranking = [
        product_id
        for product_id in VECTOR_CANDIDATES.get(
            query.lower(),
            [],
        )
        if product_id in shard_product_ids
    ]

    # --------------------------------------------------------
    # Local RRF
    # --------------------------------------------------------

    fused_results = reciprocal_rank_fusion(
        [
            lexical_ranking,
            vector_ranking,
        ]
    )

    return [
        product_id
        for product_id, score in fused_results[
            :candidate_depth
        ]
    ]


# ============================================================
# 11. DISTRIBUTED RETRIEVAL
# ============================================================

def distributed_retrieval(
    query,
    shards,
    replicas,
    failed_shards=None,
):
    """
    Execute fan-out retrieval across all shards.

    Steps:
    1. Select replicas.
    2. Send query to each shard.
    3. Collect local results.
    4. Merge results.
    """

    start_time = perf_counter()

    selected_replicas = select_replica(
        replicas,
        failed_shards,
    )

    shard_results = {}

    # --------------------------------------------------------
    # Fan-out retrieval
    # --------------------------------------------------------

    for shard_id, replica in selected_replicas.items():

        results = retrieve_from_shard(
            query,
            shard_id,
            replica,
        )

        shard_results[shard_id] = results

    # --------------------------------------------------------
    # Result merging
    # --------------------------------------------------------

    merged_scores = defaultdict(float)

    for shard_id, ranking in shard_results.items():

        for rank, product_id in enumerate(
            ranking,
            start=1,
        ):
            merged_scores[product_id] += (
                1 / (RRF_K + rank)
            )

    merged_results = sorted(
        merged_scores.items(),
        key=lambda item: item[1],
        reverse=True,
    )

    elapsed_time = (
        perf_counter() - start_time
    ) * 1000

    return {
        "query": query,
        "shard_results": shard_results,
        "selected_replicas": selected_replicas,
        "merged_results": merged_results,
        "latency_ms": elapsed_time,
    }


# ============================================================
# 12. RERANKING
# ============================================================

def rerank_results(
    merged_results,
    reranker_scores,
):
    """
    Rerank distributed retrieval results
    using supplied Session 34 tutorial scores.
    """

    reranked = []

    for product_id, original_score in merged_results:

        reranker_score = reranker_scores.get(
            product_id,
            0.0,
        )

        reranked.append(
            (
                product_id,
                reranker_score,
                original_score,
            )
        )

    reranked.sort(
        key=lambda item: item[1],
        reverse=True,
    )

    return reranked


# ============================================================
# 13. MRR@K
# ============================================================

def reciprocal_rank_at_k(
    ranking,
    relevant_products,
    k=5,
):
    """
    Calculate Reciprocal Rank.

    If the first relevant result is at rank 1:
        RR = 1

    If it is at rank 2:
        RR = 1/2

    If no relevant result is found:
        RR = 0
    """

    for rank, product_id in enumerate(
        ranking[:k],
        start=1,
    ):

        if product_id in relevant_products:
            return 1 / rank

    return 0.0


def mean_reciprocal_rank(
    rankings,
    relevance,
    k=5,
):
    """
    Calculate mean reciprocal rank
    across multiple queries.
    """

    scores = []

    for query, ranking in rankings.items():

        relevant_products = {
            product_id
            for product_id, relevance_score
            in relevance.get(query, {}).items()
            if relevance_score > 0
        }

        score = reciprocal_rank_at_k(
            ranking,
            relevant_products,
            k,
        )

        scores.append(score)

    if not scores:
        return 0.0

    return sum(scores) / len(scores)


# ============================================================
# 14. NDCG@K
# ============================================================

def dcg_at_k(
    ranking,
    relevance,
    k=5,
):
    """
    Calculate Discounted Cumulative Gain.

    DCG = sum((2^relevance - 1) / log2(rank + 1))
    """

    dcg = 0.0

    for rank, product_id in enumerate(
        ranking[:k],
        start=1,
    ):

        relevance_score = relevance.get(
            product_id,
            0,
        )

        gain = (
            2 ** relevance_score - 1
        )

        discount = math.log2(
            rank + 1
        )

        dcg += gain / discount

    return dcg


def ndcg_at_k(
    ranking,
    relevance,
    k=5,
):
    """
    Calculate Normalized Discounted
    Cumulative Gain.
    """

    actual_dcg = dcg_at_k(
        ranking,
        relevance,
        k,
    )

    ideal_ranking = sorted(
        relevance,
        key=lambda product_id: relevance[
            product_id
        ],
        reverse=True,
    )

    ideal_dcg = dcg_at_k(
        ideal_ranking,
        relevance,
        k,
    )

    if ideal_dcg == 0:
        return 0.0

    return actual_dcg / ideal_dcg


# ============================================================
# 15. EVALUATION
# ============================================================

def evaluate_retrieval(
    queries,
    shards,
    replicas,
):
    """
    Evaluate distributed retrieval
    using MRR@5 and NDCG@5.
    """

    mrr_scores = []
    ndcg_scores = []

    query_rankings = {}

    total_latency = 0.0

    for query in queries:

        result = distributed_retrieval(
            query,
            shards,
            replicas,
        )

        merged_ranking = [
            product_id
            for product_id, score
            in result["merged_results"]
        ]

        reranked_results = rerank_results_fn(
            result["merged_results"]
        )

        reranked_ranking = [
            product_id
            for product_id, score, original_score
            in reranked_results
        ]

        query_rankings[query] = (
            reranked_ranking
        )

        relevance = RELEVANCE_JUDGMENTS.get(
            query,
            {},
        )

        relevant_products = {
            product_id
            for product_id, score
            in relevance.items()
            if score > 0
        }

        mrr = reciprocal_rank_at_k(
            reranked_ranking,
            relevant_products,
            k=5,
        )

        ndcg = ndcg_at_k(
            reranked_ranking,
            relevance,
            k=5,
        )

        mrr_scores.append(mrr)
        ndcg_scores.append(ndcg)

        total_latency += result["latency_ms"]

    mean_mrr = (
        sum(mrr_scores) / len(mrr_scores)
        if mrr_scores
        else 0.0
    )

    mean_ndcg = (
        sum(ndcg_scores) / len(ndcg_scores)
        if ndcg_scores
        else 0.0
    )

    average_latency = (
        total_latency / len(queries)
        if queries
        else 0.0
    )

    return {
        "query_rankings": query_rankings,
        "mean_mrr_at_5": mean_mrr,
        "mean_ndcg_at_5": mean_ndcg,
        "average_latency_ms": average_latency,
    }


def rerank_results_fn(merged_results):
    """
    Helper used by evaluation.
    """

    return rerank_results(
        merged_results,
        RERANKER_SCORES,
    )


# ============================================================
# 16. RANDOMIZED A/B EXPERIMENT
# ============================================================

def run_ab_experiment(
    number_of_users=100,
    seed=RANDOM_SEED,
):
    """
    Randomly assign users to A or B.

    A = baseline retrieval
    B = distributed retrieval

    This is a local educational experiment.
    """

    random_generator = random.Random(seed)

    assignments = {
        "A": [],
        "B": [],
    }

    for user_id in range(
        1,
        number_of_users + 1,
    ):

        group = random_generator.choice(
            ["A", "B"]
        )

        assignments[group].append(
            f"user-{user_id}"
        )

    return assignments


# ============================================================
# 17. DISPLAY RESULTS
# ============================================================

def display_results(result):
    """
    Display shard, replica,
    and merged retrieval results.
    """

    print("\n" + "=" * 65)
    print("DISTRIBUTED RETRIEVAL RESULTS")
    print("=" * 65)

    print(
        f"\nQuery: {result['query']}"
    )

    print("\nSelected replicas:")

    for shard_id, replica in (
        result["selected_replicas"].items()
    ):

        print(
            f"{shard_id}: "
            f"{replica['replica_id']} "
            f"({replica['role']})"
        )

    print("\nShard results:")

    for shard_id, ranking in (
        result["shard_results"].items()
    ):

        print(
            f"{shard_id}: {ranking}"
        )

    print("\nMerged ranking:")

    for rank, (product_id, score) in enumerate(
        result["merged_results"],
        start=1,
    ):

        product = PRODUCT_MAP[product_id]

        print(
            f"{rank}. {product_id} - "
            f"{product['name']} "
            f"(score={score:.4f})"
        )

    print(
        f"\nEnd-to-end latency: "
        f"{result['latency_ms']:.3f} ms"
    )


# ============================================================
# 18. SAVE EVALUATION REPORT
# ============================================================

def save_evaluation_report(
    evaluation,
    ab_assignments,
):
    """
    Save Session 35 evaluation output.
    """

    report_path = (
        OUTPUT_DIR
        / "session35_evaluation_report.txt"
    )

    with report_path.open(
        "w",
        encoding="utf-8",
    ) as file:

        file.write(
            "SESSION 35: DISTRIBUTED "
            "RETRIEVAL EVALUATION\n"
        )

        file.write("=" * 60 + "\n\n")

        file.write(
            "Mean MRR@5: "
            f"{evaluation['mean_mrr_at_5']:.3f}\n"
        )

        file.write(
            "Mean NDCG@5: "
            f"{evaluation['mean_ndcg_at_5']:.3f}\n"
        )

        file.write(
            "Average latency: "
            f"{evaluation['average_latency_ms']:.3f} ms\n\n"
        )

        file.write("A/B Experiment:\n")

        file.write(
            f"Group A users: "
            f"{len(ab_assignments['A'])}\n"
        )

        file.write(
            f"Group B users: "
            f"{len(ab_assignments['B'])}\n"
        )

        file.write(
            "\nQuery rankings:\n"
        )

        for query, ranking in (
            evaluation["query_rankings"].items()
        ):

            file.write(
                f"{query}: {ranking}\n"
            )

    print(
        f"\nReport saved to: {report_path}"
    )


# ============================================================
# 19. TESTS
# ============================================================

def run_tests():
    """
    Run Session 35 educational tests.
    """

    tests_passed = 0
    total_tests = 9

    # Test 1: Shard partitioning
    shards = partition_products(
        PRODUCTS,
        NUMBER_OF_SHARDS,
    )

    test1 = (
        len(shards) == NUMBER_OF_SHARDS
    )

    print(
        f"Test 1 - Shard partitioning: "
        f"{test1}"
    )

    tests_passed += test1

    # Test 2: Every product is assigned
    all_shard_products = []

    for product_ids in shards.values():
        all_shard_products.extend(
            product_ids
        )

    test2 = (
        sorted(all_shard_products)
        == sorted(PRODUCT_MAP.keys())
    )

    print(
        f"Test 2 - All products assigned: "
        f"{test2}"
    )

    tests_passed += test2

    # Test 3: Replica creation
    replicas = create_replicas(
        shards,
        REPLICAS_PER_SHARD,
    )

    test3 = all(
        len(replica_list)
        == REPLICAS_PER_SHARD
        for replica_list in replicas.values()
    )

    print(
        f"Test 3 - Replica creation: "
        f"{test3}"
    )

    tests_passed += test3

    # Test 4: Failover
    selected = select_replica(
        replicas,
        failed_shards={"shard-1"},
    )

    test4 = (
        selected["shard-1"]["replica_id"]
        == "replica-1"
    )

    print(
        f"Test 4 - Primary failover: "
        f"{test4}"
    )

    tests_passed += test4

    # Test 5: Fan-out retrieval
    result = distributed_retrieval(
        DEMO_QUERY,
        shards,
        replicas,
    )

    test5 = (
        len(result["shard_results"])
        == NUMBER_OF_SHARDS
    )

    print(
        f"Test 5 - Fan-out retrieval: "
        f"{test5}"
    )

    tests_passed += test5

    # Test 6: Result merging
    test6 = (
        len(result["merged_results"]) > 0
    )

    print(
        f"Test 6 - Result merging: "
        f"{test6}"
    )

    tests_passed += test6

    # Test 7: MRR range
    mrr = reciprocal_rank_at_k(
        ["P101", "P102", "P103"],
        {"P102"},
        k=5,
    )

    test7 = (
        0 <= mrr <= 1
    )

    print(
        f"Test 7 - MRR calculation: "
        f"{test7}"
    )

    tests_passed += test7

    # Test 8: NDCG range
    ndcg = ndcg_at_k(
        ["P101", "P102", "P103"],
        {
            "P101": 2,
            "P102": 1,
            "P103": 0,
        },
        k=5,
    )

    test8 = (
        0 <= ndcg <= 1
    )

    print(
        f"Test 8 - NDCG calculation: "
        f"{test8}"
    )

    tests_passed += test8

    # Test 9: A/B assignment
    assignments = run_ab_experiment(
        number_of_users=100,
    )

    test9 = (
        len(assignments["A"])
        + len(assignments["B"])
        == 100
    )

    print(
        f"Test 9 - A/B assignment: "
        f"{test9}"
    )

    tests_passed += test9

    print("\n" + "=" * 65)

    print(
        f"Tests passed: "
        f"{tests_passed}/{total_tests}"
    )

    print("=" * 65)

    return tests_passed == total_tests


# ============================================================
# 20. MAIN PROGRAM
# ============================================================

def main():

    print("=" * 65)
    print(
        "SESSION 35: DISTRIBUTED RETRIEVAL "
        "AND EVALUATION DESIGN"
    )
    print("=" * 65)

    # Create shards
    shards = partition_products(
        PRODUCTS,
        NUMBER_OF_SHARDS,
    )

    print("\nShard partitioning:")

    for shard_id, product_ids in (
        shards.items()
    ):

        print(
            f"{shard_id}: {product_ids}"
        )

    # Create replicas
    replicas = create_replicas(
        shards,
        REPLICAS_PER_SHARD,
    )

    # Simulate one failed primary
    failed_shards = {
        "shard-1"
    }

    # Run distributed retrieval
    result = distributed_retrieval(
        DEMO_QUERY,
        shards,
        replicas,
        failed_shards,
    )

    display_results(result)

    # Run evaluation
    queries = list(
        RELEVANCE_JUDGMENTS.keys()
    )

    evaluation = evaluate_retrieval(
        queries,
        shards,
        replicas,
    )

    print("\n" + "=" * 65)
    print("EVALUATION")
    print("=" * 65)

    print(
        f"Mean MRR@5: "
        f"{evaluation['mean_mrr_at_5']:.3f}"
    )

    print(
        f"Mean NDCG@5: "
        f"{evaluation['mean_ndcg_at_5']:.3f}"
    )

    print(
        f"Average latency: "
        f"{evaluation['average_latency_ms']:.3f} ms"
    )

    # Run randomized A/B experiment
    assignments = run_ab_experiment(
        number_of_users=100,
    )

    print("\nA/B Experiment:")

    print(
        f"Group A users: "
        f"{len(assignments['A'])}"
    )

    print(
        f"Group B users: "
        f"{len(assignments['B'])}"
    )

    # Save report
    save_evaluation_report(
        evaluation,
        assignments,
    )

    # Run tests
    run_tests()


if __name__ == "__main__":
    main()
