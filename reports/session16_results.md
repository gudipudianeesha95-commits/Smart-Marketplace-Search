# Session 16: Latency Percentiles with t-digest

## 1. Objective

To estimate response-time percentiles using the t-digest data structure and compare the estimates with exact percentiles.

## 2. Theory

In a search system, average response time does not show how slow some requests may be.

Percentiles help us understand the response-time distribution:

- **p50:** 50% of requests completed within this time. It represents the median.
- **p95:** 95% of requests completed within this time.
- **p99:** 99% of requests completed within this time. It helps identify very slow requests.

t-digest is a data structure that summarizes a large collection of numeric values using centroids. It supports approximate quantile queries while using less storage than retaining every value.

It provides practical accuracy, especially for tail percentiles, but does not guarantee a universal strict error bound.

## 3. Input Fixture

A simulated dataset of 10,000 search response times was generated using a fixed random seed.

The dataset contains:
- Normal response times between 10 and 100 ms.
- Moderately slow response times between 100 and 500 ms.
- Very slow response times between 500 and 1500 ms.

| Property | Observed value |
|---|---:|
| Total requests | 10,000 |
| Minimum latency | 10.00 ms |
| Maximum latency | 1469.77 ms |
| Latency unit | Milliseconds |

## 4. Exact Percentiles

The exact percentiles were calculated using the nearest-rank method.

| Percentile | Exact latency |
|---|---:|
| p50 | 58.21 ms |
| p95 | 162.22 ms |
| p99 | 493.45 ms |

These values were used as the reference for evaluating t-digest.

## 5. t-digest Configuration

The experiment used three delta settings:

| Setting | Delta | Centroids |
|---|---:|---:|
| High compression | 0.05 | 150 |
| Medium compression | 0.01 | 612 |
| Low compression | 0.005 | 1069 |

A smaller delta generally retains more centroids and provides a finer summary. A larger delta generally produces stronger compression with fewer centroids.

## 6. Results

### High compression (delta = 0.05)

| Percentile | Exact (ms) | Estimate (ms) | Absolute error (ms) |
|---|---:|---:|---:|
| p50 | 58.21 | 58.13 | 0.08 |
| p95 | 162.22 | 164.51 | 2.29 |
| p99 | 493.45 | 513.65 | 20.20 |

Centroids: 150

### Medium compression (delta = 0.01)

| Percentile | Exact (ms) | Estimate (ms) | Absolute error (ms) |
|---|---:|---:|---:|
| p50 | 58.21 | 58.17 | 0.03 |
| p95 | 162.22 | 162.36 | 0.14 |
| p99 | 493.45 | 494.91 | 1.46 |

Centroids: 612

### Low compression (delta = 0.005)

| Percentile | Exact (ms) | Estimate (ms) | Absolute error (ms) |
|---|---:|---:|---:|
| p50 | 58.21 | 58.17 | 0.03 |
| p95 | 162.22 | 162.39 | 0.18 |
| p99 | 493.45 | 494.74 | 1.30 |

Centroids: 1069

## 7. Error Analysis

Absolute error