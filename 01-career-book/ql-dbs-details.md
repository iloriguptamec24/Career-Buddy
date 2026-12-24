## SQL & Databases Details (Relational DBs & Vector DB Intro)

### 1. Relational Database Fundamentals
* **Core Concepts:** Tables, rows, columns, primary keys, foreign keys, composite keys, and constraints (`NOT NULL`, `UNIQUE`, `CHECK`, `DEFAULT`)
* **Schema Design & Normalization:** One-to-One, One-to-Many, Many-to-Many relationships; 1NF, 2NF, 3NF (and when to denormalize for analytics)
* **SQL Dialects & Tools:** Understanding standard SQL vs. PostgreSQL, MySQL, SQLite, and Oracle SQL basics

### 2. Essential SQL Querying
* **DQL & Filtering:** `SELECT`, `DISTINCT`, `WHERE`, `IN`, `BETWEEN`, `LIKE`, `IS NULL`, `ORDER BY`, `LIMIT` / `FETCH FIRST`
* **Joins:** `INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`, `FULL OUTER JOIN`, `CROSS JOIN`, and self-joins
* **Aggregations & Grouping:** `COUNT()`, `SUM()`, `AVG()`, `MIN()`, `MAX()`, `GROUP BY`, `HAVING` (and `WHERE` vs. `HAVING`)
* **Conditional Logic & Functions:** `CASE WHEN`, `COALESCE()`, `NULLIF()`, string functions, and date/time manipulation

### 3. Intermediate & Analytical SQL
* **Subqueries & CTEs:** Correlated vs. non-correlated subqueries, `WITH` (Common Table Expressions), recursive CTEs
* **Window Functions:** `ROW_NUMBER()`, `RANK()`, `DENSE_RANK()`, `LAG()`, `LEAD()`, running totals with `OVER (PARTITION BY ... ORDER BY ...)`
* **Set Operations:** `UNION`, `UNION ALL`, `INTERSECT`, `EXCEPT` / `MINUS`
* **Views & Materialized Views:** Standard views for reusability vs. materialized views for precomputed analytics

### 4. Performance, Transactions & AI-Era Databases
* **DML & DDL:** `INSERT`, `UPDATE`, `DELETE`, `MERGE`, `CREATE TABLE`, `ALTER TABLE`, `DROP`, `TRUNCATE`
* **Indexing & Query Plans:** B-Tree indexes, composite indexes, reading `EXPLAIN` / `EXPLAIN ANALYZE` plans
* **Transactions & ACID:** `COMMIT`, `ROLLBACK`, isolation levels, atomicity, consistency, isolation, durability
* **Vector Databases (Prep for Step 8):** Why relational DBs differ from vector DBs (embeddings, similarity search, pgvector, ChromaDB, FAISS, Pinecone)

### 5. Practical Mini-Projects (Build Without AI Help)
* **E-Commerce Schema & Analytics Queries:** Design normalized tables (`customers`, `orders`, `order_items`, `products`) and write 10 analytical queries using joins, CTEs, and window functions
* **Monthly Retention & Cohort Query:** Use `LAG()` / `LEAD()` and `CASE WHEN` to calculate month-over-month revenue growth and repeat-customer rates
* **Python + SQLite/SQL Pipeline:** Connect to a database from Python (`sqlite3` or `sqlalchemy`), load CSV data into tables, run parameterized queries, and pull results into a Pandas DataFrame

---

[⬅ Back to Roadmap](../README.md)
