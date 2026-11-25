## Session 5: Profiling and Optimization

### Objective
To identify a performance bottleneck in the linear search implementation using Python's cProfile tool and optimize the measured bottleneck without changing the search results.

### Profiling Before Optimization
The program was profiled using:

```powershell
python src\profile_search.py
```

The profiling workload contained 20,000 products and performed 100 searches.

Before optimization:
- Total profiled time: 4.695 seconds
- Cumulative time in linear_search(): 4.684 seconds
- Number of lowercase conversions: 4,000,000
- Matching products: 4,000

The profiler identified repeated string lowercase conversion as an optimization opportunity.

### Optimization Performed
The search category was converted to lowercase once before entering the loop.

Previously, the category was converted repeatedly during every product comparison. The optimized implementation stores the lowercase category in a variable named `target_category`.

This reduces unnecessary string operations while preserving the original search conditions.

### Profiling After Optimization
After optimization:
- Total profiled time: 3.380 seconds
- Cumulative time in linear_search(): 3.374 seconds
- Number of lowercase conversions: 2,000,100
- Matching products: 4,000

### Performance Comparison

| Measurement | Before | After |
|---|---:|---:|
| Total profiled time | 4.695 s | 3.380 s |
| Lowercase conversions | 4,000,000 | 2,000,100 |
| Matching products | 4,000 | 4 |

The number of lowercase conversions decreased by approximately 50%. The total profiled time decreased by approximately 28%.

### Correctness
The optimized program returned the same number of matching products as the original implementation. The search conditions were preserved.

### Complexity
- Time complexity: O(n)
- Auxiliary space complexity: O(k), where k is the number of matching products

### Conclusion
Profiling helped identify repeated lowercase conversion as a performance bottleneck. Moving the category conversion outside the loop reduced unnecessary operations and improved the measured performance without changing the search results.

The timing values are specific to this machine and profiling workload. They may vary across repeated executions.
