# M1: Computational Model Comparison
## Smart Marketplace Search and Real-Time Analytics System

### 1. Objective

The objective of this experiment is to compare linear search with a hash-based category index for searching marketplace products.

The experiment evaluates:
- Number of products checked
- Search execution time
- Index construction time
- Correctness of results
- Batch search performance

### 2. Dataset

The experiment used synthetic product data based on the project's product catalogue.

Dataset sizes tested:
- 20 products
- 100 products
- 1,000 products
- 10,000 products

The search condition was:
- Category: Laptops
- Maximum price: ₹60,000
- Product stock must be greater than zero

### 3. Computational Models

#### Linear Search

Linear search checks products one by one until the entire catalogue has been examined.

Time complexity: O(n)

Space complexity: O(k), where k is the number of matching products stored.

#### Hash-Based Category Index

A category index groups products according to their category.

For example:

Laptops → laptop products  
Smartphones → smartphone products  
Accessories → accessory products

The search first retrieves the required category and then checks only the products in that category.

Expected index construction time: O(n)

Expected category lookup: O(1)

Search among category candidates: O(k), where k is the number of products in the selected category.

Additional index space: O(n)

### 4. Experimental Results

| Dataset | Linear checks | Indexed checks | Linear time (ms) | Index build (ms) | Indexed search (ms) |
|---:|---:|---:|---:|---:|---:|
| 20 | 20 | 5 | 0.0403 | 0.0373 | 0.0122 |
| 100 | 100 | 25 | 0.0425 | 0.0599 | 0.0121 |
| 1,000 | 1,000 | 250 | 0.5915 | 0.8908 | 0.1496 |
| 10,000 | 10,000 | 2,500 | 5.4443 | 4.7711 | 0.5751 |

Correctness was True for all four dataset sizes.

### 5. Batch Search

Five category and price queries were executed using the category index.

| Dataset | Number of queries | Total matching results | Batch time (ms) |
|---:|---:|---:|---:|
| 20 | 5 | 14 | 0.0319 |
| 100 | 5 | 70 | 0.0724 |
| 1,000 | 5 | 700 | 0.6709 |
| 10,000 | 5 | 7,000 | 5.8991 |

The batch search reused the category index. The reported batch time does not include index construction.

### 6. Analysis

Linear search is simple and requires no index construction. It is suitable for small catalogues or occasional searches.

The category index reduced the number of products checked by 75% in this synthetic dataset.

For a single search, index construction can make the indexed approach slower. For repeated searches, the index can be reused, reducing the cost of each subsequent search.

At 10,000 products, the total time for index construction and one indexed search was approximately 5.3462 ms, compared with 5.4443 ms for linear search. This small difference is not sufficient to establish a stable performance crossover.

### 7. Hardware and Model Limitations

The experiment was performed on a local computer using Python and in-memory data.

The timings are affected by:
- CPU performance
- Python interpreter overhead
- Operating system scheduling
- Memory and cache behavior
- Dataset size and category distribution

The experiment uses the RAM model. It does not measure actual disk block reads or network access.

The synthetic dataset repeats product records to create larger catalogues. Therefore, the results demonstrate algorithmic behavior but do not represent a unique real-world marketplace catalogue.

### 8. Conclusion

The experiment verified that both search methods return equivalent results.

Linear search is appropriate for small datasets and occasional queries because it is simple and does not require index construction.

A hash-based category index is more suitable when the catalogue is large and many searches reuse the same index.

The final design should select the search method based on measured workload, index construction cost, memory usage, and the number of repeated queries.

### 9. Individual Viva Explanation

I compared linear search with a hash-based category index.

Linear search checks every product, so its time complexity is O(n).

The category index groups products by category. It checks only the products belonging to the requested category.

In my experiment, the category index reduced product checks from 10,000 to 2,500 for the Laptops category.

However, index construction takes additional time and memory. Therefore, indexing is more useful when the same catalogue is searched repeatedly.

Both methods returned the same results, so correctness was maintained.