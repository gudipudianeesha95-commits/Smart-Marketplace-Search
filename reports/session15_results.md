# Session 15: Count-Min Sketch

## 1. Objective

To implement a Count-Min Sketch data structure to estimate the frequency of search queries in a large data stream using limited memory.

## 2. Theory

Count-Min Sketch is a probabilistic data structure used to estimate how many times an item appears in a stream.

It uses:
- A two-dimensional table of counters.
- Multiple hash functions.
- A minimum operation to estimate frequency.

When a query arrives, the corresponding counter in each row is increased.

To estimate the frequency of a query, the sketch checks its counters and returns the minimum counter value.

## 3. Input

The test stream contains the following search queries:

| Query | Frequency |
|---|---:|
| laptop | 500 |
| mobile | 300 |
| headphones | 120 |
| tablet | 50 |
| camera | 20 |
| rare-query | 3 |
| **Total** | **993** |

The exact frequencies were calculated using a dictionary for comparison.

## 4. Configuration

| Parameter | Value |
|---|---:|
| Epsilon (ε) | 0.05 |
| Delta (δ) | 0.01 |
| Width | 55 |
| Depth | 5 |
| Total counter cells | 275 |

### Parameter selection

The width is calculated using:

Width = ceil(e / ε)

Width = ceil(2.718 / 0.05) = 55

The depth is calculated using:

Depth = ceil(ln(1 / δ))

Depth = ceil(ln(100)) = 5

The selected parameters provide a small table while maintaining a useful accuracy guarantee.

## 5. Algorithm

1. Create a Count-Min Sketch table.
2. Generate a hash index