
# Session 14 – HyperLogLog

## Project
Smart Marketplace Search and Real-Time Analytics System

## Session
Session 14 – HyperLogLog for Cardinality Estimation

## Objective
To implement HyperLogLog and estimate the number of distinct product IDs in a large event dataset using a small number of registers.

## 1. Theory

HyperLogLog (HLL) is a probabilistic data structure used to estimate the number of unique elements in a dataset.

It is useful when a dataset contains millions of events and storing every unique element requires too much memory.

HyperLogLog:
- Uses hashing to process input elements.
- Divides elements among registers.
- Stores information about the maximum observed hash pattern.
- Estimates the number of distinct elements using register values.

HLL provides an approximate count rather than an exact count.

## 2. Implementation

The program was implemented using Python.

The implementation uses:
- SHA-256 hashing
- 64-bit hash values
- Register indexing using precision bits
- Register updates based on hash rank
- HyperLogLog estimation formula
- Small-range correction

The precision parameter was set to 10.

The number of registers is:

m = 2^10 = 1024

## 3. Test Dataset

The program generated 10,000 unique product IDs.

Each product ID was added twice to the HyperLogLog structure.

Total product events:

20,000

Exact unique product count:

10,000

## 4. Experimental Results

| Parameter | Result |
|---|---:|
| Total product events | 20,000 |
| Exact unique products | 10,000 |
| Estimated unique products | 10,205 |
| Absolute error | 205.49 |
| Relative error | 2.05% |
| Precision | 10 |
| Number of registers | 1,024 |
| Expected standard error | 3.25% |

## 5. Error Analysis

The relative error was calculated as:

Relative Error = (Absolute Error / Exact Count) × 100

The measured relative error was 2.05%.

The theoretical standard error for HyperLogLog is approximately:

1.04 / √m

For 1,024 registers, the expected standard error is approximately 3.25%.

The observed error of 2.05% is within the expected standard error.

## 6. Observation

HyperLogLog estimated 10,205 unique products, while the exact count was 10,000.

The estimate was close to the actual count.

Adding each product twice did not cause the estimate to increase to 20,000 because HyperLogLog estimates distinct elements rather than total events.

The implementation maintained 1,024 registers.

Note: The program reports the number of registers as 1,024. This is not the exact Python runtime memory usage because Python lists and integer objects require additional memory.

## 7. Conclusion

In this session, HyperLogLog was implemented and tested for cardinality estimation.

The structure estimated the number of unique product IDs with a relative error of 2.05%.

The experiment demonstrated that HyperLogLog can estimate distinct product counts efficiently without storing every unique product ID.

It can be used in marketplace analytics to estimate:
- Unique product views
- Unique visitors
- Distinct search queries
- Unique products in large event streams
