# Smart Marketplace Search and Real-Time Analytics System

**Advanced Data Structures and Engineering Systems (AEDS) Project**  
**Academic Year:** 2026–2027  
**Course:** Advanced Data Structures  
**Project Type:** Project-Based Learning (PBL)

---

## 1. Project Overview

The **Smart Marketplace Search and Real-Time Analytics System** is an academic project developed to demonstrate how advanced data structures, algorithm engineering techniques, and efficient search algorithms can be applied to a real-world e-commerce marketplace.

The project simulates a smart online shopping platform where users can search for products, filter results, view product information, and explore inventory availability. Alongside the marketplace interface, the system implements and evaluates data structures and algorithms that improve search efficiency, ranking quality, memory usage, and inventory management.

The project combines theoretical concepts from Advanced Data Structures with practical implementation, performance evaluation, and a graphical dashboard.

The system is designed around a product catalogue containing information such as product ID, title, description, category, price, stock quantity, and version.

---

## 2. Problem Statement

Traditional marketplace search systems may face several challenges as the product catalogue grows:

- Searching through large product collections can become computationally expensive.
- Repeated queries may require unnecessary recomputation.
- Duplicate search results can reduce the quality of the displayed catalogue.
- Product descriptions contain text that must be indexed and searched efficiently.
- Search results need to be ranked according to their relevance to the user's query.
- Inventory information must be updated consistently.
- Distributed product data must be retrieved efficiently from multiple shards.
- Search performance must be evaluated using measurable metrics.

The objective of this project is to design and implement a marketplace search prototype that addresses these challenges using appropriate data structures and algorithm engineering techniques.

---

## 3. Project Objectives

The major objectives of the project are:

1. To understand and implement advanced data structures used in search and catalogue systems.
2. To analyse algorithmic time complexity, space complexity, and practical performance.
3. To develop efficient product search and retrieval methods.
4. To implement text indexing and relevance-based ranking techniques.
5. To improve search quality by combining multiple retrieval methods.
6. To implement caching and reranking for improved search performance.
7. To explore distributed retrieval using data sharding and replication.
8. To maintain product inventory information using version-based updates.
9. To evaluate the system using test cases, performance measurements, and search-quality metrics.
10. To develop a professional graphical marketplace dashboard for demonstrating the project.

---

## 4. System Features

### 4.1 Product Catalogue Management

The system maintains a structured product catalogue using a CSV file.

Each product contains:

- Product ID
- Product title
- Product description
- Category
- Price
- Stock quantity
- Version number

The catalogue supports products from categories such as laptops, accessories, books, phones, electronics, watches, microphones, and speakers.

### 4.2 Product Search

The project explores different search strategies, beginning with exact catalogue scanning and progressing toward more efficient retrieval techniques.

Search functionality includes:

- Keyword-based product search
- Text-based product retrieval
- Search result filtering
- Duplicate result removal
- Relevance-based ranking

### 4.3 Text Indexing

Text indexing structures are used to organize product descriptions and support efficient retrieval.

The project includes techniques such as:

- Inverted indexes and posting lists
- Term-based retrieval
- BM25 relevance scoring
- Suffix-based text processing
- Search candidate generation

### 4.4 Hybrid Search

Hybrid search combines different retrieval signals to improve the quality of product search results.

The project explores combining keyword-based and other retrieval methods through score fusion.

This allows the system to consider different forms of relevance instead of relying only on a single search method.

### 4.5 Search Result Ranking

Search results are ranked according to their relevance to the user's query.

Ranking techniques explored in the project include:

- BM25
- Reciprocal Rank Fusion (RRF)
- Candidate retrieval
- Reranking

The objective is to place the most relevant products near the top of the search results.

### 4.6 Search Caching

Caching is implemented to avoid repeating expensive search operations for identical queries.

The system demonstrates:

- Cache lookup
- Cache miss
- Cache hit
- Reuse of previously computed results

Caching helps reduce repeated computation and can improve response time for frequently requested searches.

### 4.7 Distributed Retrieval

The project explores distributed catalogue retrieval using multiple shards and replicas.

Product records are distributed across shards, and retrieval operations can be performed across the distributed structure.

This demonstrates concepts such as:

- Data partitioning
- Shard-based retrieval
- Replication
- Result aggregation

### 4.8 Inventory Management

The system maintains stock information for each product.

Inventory operations include:

- Checking product availability
- Updating stock quantities
- Maintaining product versions
- Demonstrating version-based update consistency

The integrated demonstration includes an inventory update in which the stock of product P101 changes from 10 to 7, with the product version increasing from 1 to 2.

### 4.9 Graphical Marketplace Dashboard

The project includes an
