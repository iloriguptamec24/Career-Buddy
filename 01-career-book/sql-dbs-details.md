
[⬅ Back to Roadmap](../README.md)

## SQL & Databases Details (Relational DBs & Vector DB Intro)

### Side-by-Side Video Reference (Apna College vs. CampusX)

| Topic | Apna College | CampusX |
| :--- | :--- | :--- |
| **SQL Fundamentals, Keys, Constraints & DDL/DML** | <a href="http://www.youtube.com/watch?v=hlGoQC332VM&t=108s" target="_blank" rel="noopener noreferrer">SQL One Shot (DB, Tables, Keys, Constraints, DDL/DML)</a> | <a href="https://www.youtube.com/watch?v=s6xAVqYdmJ4" target="_blank" rel="noopener noreferrer">DSMP SQL Series (Playlist)</a> |
| **Querying (`SELECT`, `WHERE`, `GROUP BY`, `HAVING`)** | <a href="http://www.youtube.com/watch?v=hlGoQC332VM&t=4384s" target="_blank" rel="noopener noreferrer">SELECT, WHERE, Limit, Order By & Group By/Having (01:13:04)</a> | <a href="http://www.youtube.com/watch?v=s6xAVqYdmJ4" target="_blank" rel="noopener noreferrer">Session 34: SQL Foundations & Multi-Table Logic</a> |
| **SQL Joins (`INNER`, `LEFT`, `RIGHT`, `FULL`, `CROSS`)** | <a href="http://www.youtube.com/watch?v=hlGoQC332VM&t=8640s" target="_blank" rel="noopener noreferrer">JOINS in SQL (02:24:00)</a> \| <a href="http://www.youtube.com/watch?v=hlGoQC332VM&t=10283s" target="_blank" rel="noopener noreferrer">UNION (02:51:23)</a> | <a href="http://www.youtube.com/watch?v=s6xAVqYdmJ4&t=1016s" target="_blank" rel="noopener noreferrer">Session 34: SQL Joins (16:56)</a> |
| **Subqueries, Views & Window Functions** | <a href="http://www.youtube.com/watch?v=hlGoQC332VM&t=10434s" target="_blank" rel="noopener noreferrer">Sub Queries (02:53:54)</a> \| <a href="http://www.youtube.com/watch?v=hlGoQC332VM&t=11486s" target="_blank" rel="noopener noreferrer">MySQL Views (03:11:26)</a> | <a href="http://www.youtube.com/watch?v=3LJ-yWBQBGs" target="_blank" rel="noopener noreferrer">Session 36: Window Functions Pt 1</a> \| <a href="http://www.youtube.com/watch?v=YgizUxmBFK8" target="_blank" rel="noopener noreferrer">Pt 2 (Ranking & Running Totals)</a> \| <a href="http://www.youtube.com/watch?v=e0HQVOdfqlQ" target="_blank" rel="noopener noreferrer">Pt 3 (% Change & Quantiles)</a> |
| **Vector Databases (Prep for Step 8)** | <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=3113s" target="_blank" rel="noopener noreferrer">Vector Database (51


### 1. Relational Database Fundamentals
- **Core Concepts:** Tables, rows, columns, primary keys, foreign keys, composite keys, and constraints (`NOT NULL`, `UNIQUE`, `CHECK`, `DEFAULT`) `🟡 Open`
- **Schema Design & Normalization:** One-to-One, One-to-Many, Many-to-Many relationships; 1NF, 2NF, 3NF (and when to denormalize for analytics) `🟡 Open`
- **SQL Dialects & Tools:** Understanding standard SQL vs. PostgreSQL, MySQL, SQLite, and Oracle SQL basics `🟡 Open`

### 2. Essential SQL Querying
- **DQL & Filtering:** `SELECT`, `DISTINCT`, `WHERE`, `IN`, `BETWEEN`, `LIKE`, `IS NULL`, `ORDER BY`, `LIMIT` / `FETCH FIRST` `🟡 Open`
- **Joins:** `INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`, `FULL OUTER JOIN`, `CROSS JOIN`, and self-joins ([📝 045916](notes/sql-dbs/045916.md)) `🟡 Open`
- **Aggregations & Grouping:** `COUNT()`, `SUM()`, `AVG()`, `MIN()`, `MAX()`, `GROUP BY`, `HAVING` (and `WHERE` vs. `HAVING`) `🟡 Open`
- **Conditional Logic & Functions:** `CASE WHEN`, `COALESCE()`, `NULLIF()`, string functions, and date/time manipulation `🟡 Open`

### 3. Intermediate & Analytical SQL
- **Subqueries & CTEs:** Correlated vs. non-correlated subqueries, `WITH` (Common Table Expressions), recursive CTEs `🟡 Open`
- **Window Functions:** `ROW_NUMBER()`, `RANK()`, `DENSE_RANK()`, `LAG()`, `LEAD()`, running totals with `OVER (PARTITION BY ... ORDER BY ...)` `🟡 Open`
- **Set Operations:** `UNION`, `UNION ALL`, `INTERSECT`, `EXCEPT` / `MINUS` `🟡 Open`
- **Views & Materialized Views:** Standard views for reusability vs. materialized views for precomputed analytics `🟡 Open`

### 4. Performance, Transactions & AI-Era Databases
- **DML & DDL:** `INSERT`, `UPDATE`, `DELETE`, `MERGE`, `CREATE TABLE`, `ALTER TABLE`, `DROP`, `TRUNCATE` ([📝 045902](notes/sql-dbs/045902.md)) ([📝 045903](notes/sql-dbs/045903.md)) ([📝 045905](notes/sql-dbs/045905.md)) ([📝 045906](notes/sql-dbs/045906.md)) ([📝 045907](notes/sql-dbs/045907.md)) ([📝 045908](notes/sql-dbs/045908.md)) ([📝 045909](notes/sql-dbs/045909.md)) ([📝 045910](notes/sql-dbs/045910.md)) ([📝 045911](notes/sql-dbs/045911.md)) ([📝 045912](notes/sql-dbs/045912.md)) ([📝 045913](notes/sql-dbs/045913.md)) ([📝 045914](notes/sql-dbs/045914.md)) ([📝 045915](notes/sql-dbs/045915.md)) ([📝 045917](notes/sql-dbs/045917.md)) ([📝 045918](notes/sql-dbs/045918.md)) ([📝 045919](notes/sql-dbs/045919.md)) ([📝 045920](notes/sql-dbs/045920.md)) ([📝 045921](notes/sql-dbs/045921.md)) ([📝 045922](notes/sql-dbs/045922.md)) ([📝 045923](notes/sql-dbs/045923.md)) ([📝 045924](notes/sql-dbs/045924.md)) ([📝 045925](notes/sql-dbs/045925.md)) ([📝 045926](notes/sql-dbs/045926.md)) ([📝 045927](notes/sql-dbs/045927.md)) ([📝 045928](notes/sql-dbs/045928.md)) ([📝 045929](notes/sql-dbs/045929.md)) ([📝 045930](notes/sql-dbs/045930.md)) ([📝 045931](notes/sql-dbs/045931.md)) ([📝 045904](notes/sql-dbs/045904.md)) `🟡 Open`
- **Indexing & Query Plans:** B-Tree indexes, composite indexes, reading `EXPLAIN` / `EXPLAIN ANALYZE` plans `🟡 Open`
- **Transactions & ACID:** `COMMIT`, `ROLLBACK`, isolation levels, atomicity, consistency, isolation, durability ([📝 045958](notes/sql-dbs/045958.md)) ([📝 045957](notes/sql-dbs/045957.md)) ([📝 045956](notes/sql-dbs/045956.md)) ([📝 045955](notes/sql-dbs/045955.md)) ([📝 045954](notes/sql-dbs/045954.md)) ([📝 045953](notes/sql-dbs/045953.md)) ([📝 045952](notes/sql-dbs/045952.md)) `🟡 Open`
- **Vector Databases (Prep for Step 8):** Why relational DBs differ from vector DBs (embeddings, similarity search, pgvector, ChromaDB, FAISS, Pinecone) `🟡 Open`

### 5. Practical Mini-Projects (Build Without AI Help)
- **E-Commerce Schema & Analytics Queries:** Design normalized tables (`customers`, `orders`, `order_items`, `products`) and write 10 analytical queries using joins, CTEs, and window functions ([📝 045916](notes/sql-dbs/045916.md)) `🟡 Open`
- **Monthly Retention & Cohort Query:** Use `LAG()` / `LEAD()` and `CASE WHEN` to calculate month-over-month revenue growth and repeat-customer rates `🟡 Open`
- **Python + SQLite/SQL Pipeline:** Connect to a database from Python (`sqlite3` or `sqlalchemy`), load CSV data into tables, run parameterized queries, and pull results into a Pandas DataFrame `🟡 Open`

---

[⬅ Back to Roadmap](../README.md)
