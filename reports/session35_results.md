# Session 35: Distributed Retrieval and Evaluation

## Input Fixture

- Products: 8
- Shards: 3
- Replicas per shard: 2
- RRF k: 60
- Candidate depth: 5
- Vector rankings: illustrative Session 33 fixtures
- Reranker scores: supplied Session 34 tutorial scores

## Expected vs Observed

| Test | Expected | Observed |
|---|---|---|
| Every product is partitioned once | PASS | PASS |
| Each shard has two replicas | PASS | PASS |
| Replicas contain same products | PASS | PASS |
| Unavailable primary uses secondary | PASS | PASS |
| All shards are queried | PASS | PASS |
| Merge combines duplicate product scores | PASS | PASS |
| MRR matches known result | PASS | PASS |
| Perfect ranking gives NDCG 1 | PASS | PASS |
| Reranker keeps only candidates | PASS | PASS |

## Development Quality Results

| Query | MRR@5 | NDCG@5 |
|---|---:|---:|
| wireless headphones | 1.000 | 1.000 |
| headphones | 1.000 | 1.000 |
| bluetooth speaker | 0.250 | 0.431 |

## A/B Experiment Design

- Randomly assign eligible users to control and treatment.
- Control: existing retrieval ranking.
- Treatment: distributed hybrid retrieval and reranking.
- Primary ranking metric: NDCG@5.
- Secondary ranking metric: MRR@5.
- Guardrails: p95 latency, error rate, zero-result rate,
  and incorrect price/category filtering.
- Keep assignment stable for each user.
- Stop or review the experiment if guardrails worsen.
- No live user experiment was conducted in this session.

## Timing

Timing values are local simulation measurements.
They are not production distributed-system benchmarks.

## Individual Explanation

Products were partitioned into shards, and each shard
had two replicas. Retrieval was sent to every shard.
The shard results were merged and reranked. MRR and
NDCG were calculated using the development relevance
fixtures. Replica failover was tested locally.

## Limitations

- This is a local simulation, not a distributed service.
- Vector candidates are illustrative ranked lists.
- Reranker scores are supplied tutorial scores.
- Development judgments are not held-out evaluation.
- A/B assignment is a design demonstration only.
