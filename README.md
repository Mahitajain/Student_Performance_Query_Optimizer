# Student Performance Query Optimizer (MySQL)

## Overview
This project implements a custom query processing and optimization layer over MySQL,
inspired by internal Database Management System (DBMS) architectures.
Instead of relying only on native SQL execution, the system builds and manages
custom indexes to efficiently process analytical queries on structured student data.

The project demonstrates how real database systems optimize queries internally
using binary search, hash indexing, compressed tries, and disk-backed index persistence.

## Objectives
- Design a robust indexing system for analytical queries
- Optimize range queries using binary search
- Support prefix-based queries using a compressed trie
- Persist indexes to disk to avoid recomputation
- Compare optimized execution against native MySQL queries

## Key Features

### Custom Indexing System
- Range index using binary search for numeric attributes (final_score)
- Hash index for categorical attributes (internet)
- Compressed Trie for prefix-based queries (school)

### Disk-Backed Index Persistence
- Trie index is serialized and stored on disk
- Indexes are loaded at runtime instead of rebuilt
- Simulates disk-mapped index behavior used in real DBMSs

### Optimized Query Execution
- Multiple indexes are intersected to satisfy complex queries
- Avoids full table scans for analytical workloads
- Ensures correctness by validating results against SQL output

## Dataset
- Source: Public Student Performance Dataset (Kaggle)
- Records: ~6,320 (scaled)
- Attributes used in the Example Query:
  - final_score (numeric range queries)
  - internet (categorical filtering)
  - school (prefix-based filtering)
  - additional academic attributes for realism

Dataset scaling was performed to simulate larger analytical workloads.

## Indexing Techniques Used

Range Queries       : Binary Search on Sorted Index
Categorical Filters : Hash Index
Prefix Queries      : Compressed Trie
Index Persistence   : Disk Serialization

## How to Run
1. Import schema.sql into MySQL
2. Load dataset
3. Run Python scripts in src# Student Performance Query Processor
Custom Indexing & Query Optimization over MySQL

## How It Works
1. Student data is loaded from MySQL
2. Custom indexes are built once and reused
3. Trie index is persisted to disk
4. Queries are executed using:
   - Binary search (range filtering)
   - Hash lookup (categorical filtering)
   - Trie prefix search
5. Final records are fetched from MySQL using optimized ID filtering

## Example Query

Find students who:
- Have final score between 10 and 15
- Have internet access
- Belong to schools starting with "GP"

SQL equivalent:

SELECT *
FROM students
WHERE final_score BETWEEN 10 AND 15
AND internet = 'yes'
AND school LIKE 'GP%';

The system executes this query using custom index intersection,
producing the same result more efficiently.

## Performance Evaluation

Query Evaluated:
final_score BETWEEN 10 AND 15
AND internet = 'yes'
AND school LIKE 'GP%'

Execution Time Comparison:

Native MySQL Execution:
Average Execution Time: 0.2301 seconds

Custom Query Processor Execution:
Average Execution Time: 0.1361 seconds

Speedup:
Approximately 1.69x faster than native MySQL execution
(~41% reduction in query execution time)

Execution times were averaged over multiple runs.
Index build time was excluded from query execution measurement.

Detailed results are available in:
results/performance_comparison.txt

## Tech Stack
- Database: MySQL
- Language: Python
- Concepts: DBMS Internals, Indexing, Query Optimization
- Library: mysql-connector-python
