
# Session 13 – Probabilistic Data Structures

## Project
Smart Marketplace Search and Real-Time Analytics System

## Session
Session 13 – Bloom Filters, Counting Bloom Filters, and Cuckoo Filters

## Objective
To implement and test probabilistic data structures for efficient product membership checking in a marketplace catalogue.

## 1. Basic Bloom Filter

### Theory
A Bloom Filter is a space-efficient probabilistic data structure used to check whether an element may be present in a set.

It uses:
- A bit array
- Multiple hash functions

A Bloom Filter can return:
- Definitely absent
- Possibly present

It does not produce false negatives, but it may produce false positives.

### Implementation
Implemented a Bloom Filter using:
- SHA-256 hashing
- Double hashing
- Byte array for storing bits
- Configurable false-positive probability

### Test Results

| Parameter | Result |
|---|---:|
| Expected items | 100 |
| Inserted items | 100 |
| Bit array size | 959 bits |
| Hash functions | 7 |
| Memory used | 120 bytes |
| False negatives | 0 |
| Absent IDs tested | 5000 |
| False positives | 62 |
| Measured false-positive rate | 1.24% |
| Expected false-positive rate | 1.001% |

### Observation
All inserted product IDs were found correctly. No false negatives occurred.

The measured false-positive rate was close to the expected rate of approximately 1%.

## 2. Counting Bloom Filter

### Theory
A Counting Bloom Filter replaces each bit with a counter.

It supports:
- Insertion
- Membership checking
- Deletion

When an item is inserted, its counters are increased. When it is removed, the corresponding counters are decreased.

### Test Data
P101, P102, P103, P104, P105

### Test Results
- All five products were present before deletion.
- P103 was deleted successfully.
- P103 was reported as absent after deletion.
- P101, P102, P104, and P105 remained present.

### Observation
Counting Bloom Filters support deletion, unlike ordinary Bloom Filters.

Care must be taken when deleting items because false positives may cause incorrect counter updates.

## 3. Cuckoo Filter

### Theory
A Cuckoo Filter stores short fingerprints of items in buckets.

It supports:
- Insertion
- Membership checking
- Deletion

If the first bucket is full, the filter may try an alternate bucket by relocating an existing fingerprint.

### Test Data
P101, P102, P103, P104, P105

### Test Results
- All five products were inserted successfully.
- All five products were found before deletion.
- P103 was deleted successfully.
- P103 was reported as absent after deletion.
- The other four products remained present.

### Observation
The Cuckoo Filter demonstrated fingerprint-based membership checking and deletion.

The implementation uses a simplified relocation strategy for educational purposes.

## 4. Comparison

| Feature | Bloom Filter | Counting Bloom Filter | Cuckoo Filter |
|---|---|---|---|
| Membership checking | Yes | Yes | Yes |
| Insertion | Yes | Yes | Yes |
| Deletion | No safe deletion | Yes | Yes |
| False positives possible | Yes | Yes | Yes |
| Storage | Bits | Counters | Fingerprints |

## 5. Conclusion

In this session, three probabilistic data structures were implemented and tested.

The Bloom Filter provided memory-efficient membership checking and achieved a measured false-positive rate of 1.24%.

The Counting Bloom Filter demonstrated deletion using counters.

The Cuckoo Filter demonstrated insertion, lookup, and deletion using fingerprints and buckets.

These structures can help reduce unnecessary exact product lookups in a large marketplace catalogue.
