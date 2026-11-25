# Session 36: Integrated Demonstration and Engineering Review

## Input Fixture

- Product source: Session 35 existing catalogue
- Product count: 8
- Frozen queries: wireless headphones, bluetooth earbuds, gaming headset
- Catalogue version after stock update: 2

## Expected vs Observed

| Acceptance check | Observed |
|---|---|
| Catalogue imported | PASS |
| Duplicate import skipped | PASS |
| Stock update applied | PASS |
| Old version preserved | PASS |
| Filtered search valid | PASS |
| Event replay completed | PASS |
| Retrieval variants evaluated | PASS |

Acceptance checks: **7/7**

## Catalogue and Version Trace

- P101 stock at version 1: 10
- P101 stock at current version: 7
- Duplicate records skipped: 1

## Filtered Hybrid Search

Query: `wireless headphones`

Filters:
- Category: Electronics
- Maximum price: Rs. 2500
- In stock: Yes

Observed product IDs: ['P101', 'P108', 'P105', 'P102', 'P106']

## Search Analytics

- Total searches: 4
- Unique queries: 4
- Successful searches: 3
- Zero-result searches: 1
- Success rate: 75.00%
- Zero-result rate: 25.00%

## Frozen Evaluation

| Method | MRR@5 | NDCG@5 | Average latency (ms) |
|---|---:|---:|---:|
| baseline | 1.000 | 0.644 | 0.040 |\n| lexical | 1.000 | 0.771 | 0.025 |\n| vector | 1.000 | 1.000 | 0.005 |\n| hybrid | 1.000 | 0.979 | 0.060 |\n| reranked | 1.000 | 0.913 | 0.075 |\n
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
