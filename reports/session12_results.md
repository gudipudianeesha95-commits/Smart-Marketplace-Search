# Session 12: Offline Query Processing

## Project
Smart Marketplace Search and Real-Time Analytics System

## Objective
To process range queries efficiently using naive scanning, square-root decomposition, and Mo’s Algorithm.

## Dataset
- Product-view events: 12
- Queries: 5
- Block size: 3

## Methods Implemented
1. Naive distinct-count query
2. Square-root decomposition
3. Mo’s Algorithm
4. Sorted-block range query using binary search

## Correctness Results
All five sample queries produced matching answers using the naive, square-root, and Mo methods.

The square-root distinct-query trace returned 5 distinct products for range [2, 7].

The sorted-block query returned 6 values less than or equal to 15 in range [2, 10].

## Large Benchmark
- Dataset size: 500 product-view events
- Number of queries: 300
- Naive positions examined: 39,415
- Mo pointer movements: 11,422
- All answers correct: True

Mo’s Algorithm required approximately 71% fewer pointer movements than the naive method's scanned positions in this benchmark.

## Conclusion
Session 12 demonstrated offline range-query processing and square-root techniques. The results show that Mo’s Algorithm can reduce repeated range scanning for a large batch of queries, while square-root decomposition and sorted blocks provide alternative ways to process range queries efficiently.