## Real Marketplace Product Search

### Dataset
- Input file: `data/products.csv`
- Products loaded: 20
- Combined description length: 662 characters
- Suffix array construction time observed: 0.00248210 seconds

### Search Results

| Query | Direct Search Product IDs | Suffix Array Product IDs | Correct |
|---|---|---|---|
| laptop | P001, P002, P004, P005, P006, P009, P010 | P001, P002, P004, P005, P006, P009, P010 | True |
| programming | P001, P007, P011, P012 | P001, P007, P011, P012 | True |
| coding | P002 | P002 | True |
| xyz | No matches | No matches | True |

### Document Boundary Handling
Product descriptions are combined using the `#` separator. Search results are accepted only when the complete match is inside one product description. This prevents matches from crossing product boundaries.

### Expected vs Observed
The expected result was that suffix-array search would return the same product IDs as direct description scanning.

Observed result: all four marketplace queries returned matching product IDs, and every correctness check was `True`.

### Conclusion
The suffix-array substring search was tested successfully on the marketplace product dataset. It returned the same matching products as direct scanning for all tested queries, including a query with no matches.
