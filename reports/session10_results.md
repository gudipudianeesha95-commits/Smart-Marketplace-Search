
# Session 10: Suffix Automaton

## 1. Objective

To implement a suffix automaton for substring searching and compare its search results with direct searching using the marketplace product dataset.

## 2. Input

Fixture documents:
- banana
- bandana

Marketplace dataset:
- data/products.csv
- 20 products

## 3. Implementation

The suffix automaton contains:
- States
- Character transitions
- Suffix links
- Clone states

The implementation builds a suffix automaton for each product description and searches for a given pattern by following character transitions.

## 4. Fixture Test Results

| Document | Pattern | Expected | Observed |
|---|---|---|---|
| banana | ana | True | True |
| banana | band | False | False |
| banana | xyz | False | False |
| bandana | ana | True | True |
| bandana | band | True | True |
| bandana | xyz | False | False |

All fixture tests passed.

## 5. Marketplace Search Results

| Pattern | Direct Search | Suffix Automaton | Correctness |
|---|---|---|---|
| laptop | 7 products | 7 products | True |
| programming | 4 products | 4 products | True |
| coding | 1 product | 1 product | True |
| xyz | 0 products | 0 products | True |

Matching product IDs were identical for direct search and suffix automaton search.

## 6. Automaton Statistics

Products loaded: 20

Total states across product automata: 863

Total clones across product automata: 201

## 7. Complexity

For a text of length n, suffix automaton construction takes O(n) time and O(n) space in the standard algorithm.

Pattern searching takes O(m) time, where m is the pattern length, after the automaton has been constructed.

For multiple product descriptions, the total construction cost depends on the combined length of the descriptions.

## 8. Conclusion

The suffix automaton was successfully implemented and tested.

The fixture tests and marketplace tests passed. The suffix automaton returned the same product IDs as direct searching for all tested patterns.

The automaton can be reused for repeated searches after construction, making it suitable for a search-indexing approach.
