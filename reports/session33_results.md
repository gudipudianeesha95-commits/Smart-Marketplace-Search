# Session 33: Hybrid Retrieval with RRF

## Input fixture

BM25 candidates are obtained from Session 32.
Vector candidates in this exercise are illustrative sample rankings,
not results from a real vector index.

## RRF configuration

- Smoothing constant k: 60
- Candidate depth per source: 5
- Rank starts at 1.

## Fusion formula

RRF_score(product) = sum(1 / (k + rank))

## Hand calculation

- P101 expected: 0.016393
- P101 observed: 0.016393
- P102 expected: 0.032522
- P102 observed: 0.032522
- P103 expected: 0.016129
- P103 observed: 0.016129

## Fixture tests

Tests passed: 8/8

## Development-set quality table

| Query | BM25 MRR@5 | Vector MRR@5 | Hybrid MRR@5 |
|---|---:|---:|---:|
| wireless headphones | 1.000 | 1.000 | 1.000 |
| headphones | 1.000 | 1.000 | 1.000 |
| bluetooth speaker | 1.000 | 1.000 | 1.000 |

| Mean | 1.000 | 1.000 | 1.000 |

## Observed hybrid ranking

Query: wireless headphones

1. P101 — RRF score 0.032522
2. P108 — RRF score 0.032266
3. P102 — RRF score 0.016129
4. P107 — RRF score 0.015873
5. P103 — RRF score 0.015625

## Expected versus observed result

The hand-calculated RRF scores match the program output.
Duplicate IDs are fused across source lists, and ties are
resolved deterministically using product ID.

## Individual explanation

[Write your explanation of how RRF combines ranked lists.]

## Evaluation note

The vector rankings and relevance labels are illustrative
development fixtures. They are not held-out evaluation results.