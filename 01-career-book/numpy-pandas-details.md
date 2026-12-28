
[⬅ Back to Roadmap](../README.md)

## NumPy & Pandas Details (Data Preprocessing & Analysis)
### Side-by-Side Video Reference (Apna College vs. CampusX)

| Topic | Apna College | CampusX |
| :--- | :--- | :--- |
| **Python & Data Roadmap (NumPy / Pandas Path)** | <a href="https://www.youtube.com/watch?v=XV-lIaO00H8" target="_blank" rel="noopener noreferrer">Complete Python Learning RoadMap (A to Z)</a> | <a href="https://www.youtube.com/watch?v=kq9Vmg5d7Sk" target="_blank" rel="noopener noreferrer">Pandas Part 1: Introduction to Pandas</a> |
| **Pandas Series & Core Attributes** | <a href="https://www.youtube.com/watch?v=ERCMXc8x7mc" target="_blank" rel="noopener noreferrer">Python Full Course (Lists, Dicts & File I/O)</a> | <a href="https://www.youtube.com/watch?v=zCDVUyq8lkw" target="_blank" rel="noopener noreferrer">Session 16: Pandas Series (DSMP)</a> |
| **DataFrames, Inspection & Series Ops** | <a href="https://www.youtube.com/watch?v=q3AuP01daL4" target="_blank" rel="noopener noreferrer">Python Full Course for Beginners</a> | <a href="https://www.youtube.com/watch?v=VZppgndl37A" target="_blank" rel="noopener noreferrer">Pandas Part 3: Important Functions & Attributes</a> \| <a href="https://www.youtube.com/watch?v=KoB-nvqywLM" target="_blank" rel="noopener noreferrer">Pandas Part 8: Series Operations</a> |

### 1. NumPy Fundamentals
- **N-Dimensional Arrays (`ndarray`):** Creating arrays (`np.array`, `zeros`, `ones`, `arange`, `linspace`), shapes, dimensions (`ndim`), and data types (`dtype`) ([📝 046078](notes/numpy-pandas/046078.md)) ([📝 046079](notes/numpy-pandas/046079.md)) ([📝 046080](notes/numpy-pandas/046080.md)) ([📝 046081](notes/numpy-pandas/046081.md)) ([📝 046082](notes/numpy-pandas/046082.md)) ([📝 046083](notes/numpy-pandas/046083.md)) ([📝 046084](notes/numpy-pandas/046084.md)) ([📝 046085](notes/numpy-pandas/046085.md)) ([📝 046086](notes/numpy-pandas/046086.md)) ([📝 046087](notes/numpy-pandas/046087.md)) ([📝 046088](notes/numpy-pandas/046088.md)) ([📝 046089](notes/numpy-pandas/046089.md)) ([📝 046090](notes/numpy-pandas/046090.md)) ([📝 046091](notes/numpy-pandas/046091.md)) ([📝 046092](notes/numpy-pandas/046092.md)) ([📝 046093](notes/numpy-pandas/046093.md)) `🟡 Open`
- **Indexing & Slicing:** 1D/2D/3D slicing, boolean masking, fancy indexing `🟡 Open`
- **Vectorized Operations & Broadcasting:** Element-wise math without loops, broadcasting rules, universal functions (`ufuncs`) `🟡 Open`
- **Array Manipulation & Stats:** `reshape()`, `flatten()`, `concatenate()`, `vstack()`/`hstack()`, `split()`, `mean()`, `median()`, `std()`, `axis=0` vs. `axis=1` `🟡 Open`
- **Random & Linear Algebra Basics:** `np.random.default_rng()`, dot product (`@` / `np.dot`), matrix transpose ([📝 046120](notes/numpy-pandas/046120.md)) ([📝 046119](notes/numpy-pandas/046119.md)) ([📝 046118](notes/numpy-pandas/046118.md)) ([📝 046117](notes/numpy-pandas/046117.md)) ([📝 046116](notes/numpy-pandas/046116.md)) ([📝 046115](notes/numpy-pandas/046115.md)) ([📝 046114](notes/numpy-pandas/046114.md)) ([📝 046113](notes/numpy-pandas/046113.md)) ([📝 046112](notes/numpy-pandas/046112.md)) ([📝 046111](notes/numpy-pandas/046111.md)) ([📝 046110](notes/numpy-pandas/046110.md)) ([📝 046109](notes/numpy-pandas/046109.md)) ([📝 046103](notes/numpy-pandas/046103.md)) ([📝 046102](notes/numpy-pandas/046102.md)) ([📝 046101](notes/numpy-pandas/046101.md)) ([📝 046100](notes/numpy-pandas/046100.md)) ([📝 046099](notes/numpy-pandas/046099.md)) ([📝 046098](notes/numpy-pandas/046098.md)) ([📝 046097](notes/numpy-pandas/046097.md)) ([📝 046096](notes/numpy-pandas/046096.md)) ([📝 046095](notes/numpy-pandas/046095.md)) `🟡 Open`

### 2. Pandas Core Structures & I/O
- **Series & DataFrames:** Creating from dicts, lists, and NumPy arrays; understanding index and column labels `🟡 Open`
- **Loading & Exporting Data:** `read_csv()`, `read_excel()`, `read_json()`, `read_sql()`, and exporting cleanly (`to_csv(index=False)`, `to_parquet()`) `🟡 Open`
- **Quick Inspection:** `head()`, `tail()`, `shape`, `info()`, `describe()`, `dtypes`, `value_counts()` `🟡 Open`

### 3. Data Cleaning & Transformation
- **Selection & Filtering:** `.loc[]` (label-based), `.iloc[]` (position-based), compound boolean filtering, `.query()` `🟡 Open`
- **Handling Missing & Duplicate Data:** `isna()`, `dropna()`, `fillna()`, forward/backward fill, `duplicated()`, `drop_duplicates()` `🟡 Open`
- **Type Conversion & String/Date Ops:** `astype()`, `pd.to_numeric()`, `pd.to_datetime()`, `.str` accessor methods, `.dt` accessor for extracting year/month/day `🟡 Open`
- **Column Operations:** Renaming columns, creating derived columns, `apply()` / `map()` vs. vectorized operations `🟡 Open`

### 4. Aggregation, Merging & Reshaping
- **GroupBy & Aggregations:** `groupby()`, `.agg()` with multiple functions, named aggregations, `transform()` `🟡 Open`
- **Combining DataFrames:** `pd.merge()` (inner, left, right, outer joins), `pd.concat()`, `.join()` `🟡 Open`
- **Reshaping:** `pivot_table()`, `melt()` (wide-to-long), `crosstab()`, multi-indexing basics `🟡 Open`
- **Sorting & Ranking:** `sort_values()`, `sort_index()`, `nlargest()` / `nsmallest()`, `rank()` `🟡 Open`

### 5. Practical Mini-Projects (Build Without AI Help)
- **Messy Sales CSV Cleaner:** Load a raw dataset with missing values, inconsistent dates, and duplicate rows; clean it and export a summary report `🟡 Open`
- **Multi-Table Join & KPI Analyzer:** Merge orders, customers, and products tables to compute monthly revenue, top categories, and retention metrics using `groupby()` and `pivot_table()` `🟡 Open`
- **NumPy-to-Pandas Feature Prep:** Normalize/standardize numeric columns using NumPy broadcasting and engineer new features inside a Pandas DataFrame ([📝 046094](notes/numpy-pandas/046094.md)) `🟡 Open`

---

[⬅ Back to Roadmap](../README.md)
