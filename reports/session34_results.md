# Session 34: Reranking and Caching

## Objective
Reuse Session 33 hybrid candidates, rerank them using supplied
query-product scores, measure reranking-stage latency, and
test version-aware query caching.

## Input Fixture
- Query: wireless headphones
- Session 33 hybrid candidates: ['P101', 'P108', 'P102', 'P107', 'P103']
- Relevant products: {sorted(relevant_product_ids)}
- Reranker scores: supplied educational fixture scores
- Cross-encoder model: not implemented

## Expected vs Observed
- Original RRF order: ['P101', 'P108', 'P102', 'P107', 'P103']
- Reranked order: ['P108', 'P101', 'P102', 'P107', 'P103']
- RRF MRR@5: 1.000
- Reranked MRR@5: 1.000
- Reranking-stage latency: 0.017000 ms

## Cache Demonstration
- First request was a hit: False
- Repeated request was a hit: True
- Results matched: True
- Cache hits: 1
- Cache misses: 2

## Catalogue Update
- P108 price changed from Rs. 2000 to Rs. 2800
- Maximum price filter: Rs. 2200
- Updated request was a cache hit: False
- Updated result IDs: ['P102', 'P107', 'P103']
- P108 excluded: True

## Tests
- Passed: 8/8

## Individual Explanation
The reranker changes the order of the limited hybrid candidate list
using supplied query-product scores. These scores are not produced
by a trained cross-encoder. The reranking latency measures only
the local reranking function and is not a production latency claim.

The query cache includes the normalized query, category filter,
maximum-price filter, index version, and reranker version.
After a catalogue update, the index version changes so an old
price-filtered result is not returned as current.

Warm-cache and cold-cache timings were not compared.

## Result
Session 34 implementation and cache-correctness tests completed.