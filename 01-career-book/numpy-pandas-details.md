## NumPy & Pandas Details (Data Preprocessing & Analysis)

### 1. NumPy Fundamentals
- **N-Dimensional Arrays (`ndarray`):** Creating arrays (`np.array`, `zeros`, `ones`, `arange`, `linspace`), shapes, dimensions (`ndim`), and data types (`dtype`) `🟡 Open`
- **Indexing & Slicing:** 1D/2D/3D slicing, boolean masking, fancy indexing `🟡 Open`
- **Vectorized Operations & Broadcasting:** Element-wise math without loops, broadcasting rules, universal functions (`ufuncs`) `🟡 Open`
- **Array Manipulation & Stats:** `reshape()`, `flatten()`, `concatenate()`, `vstack()`/`hstack()`, `split()`, `mean()`, `median()`, `std()`, `axis=0` vs. `axis=1` `🟡 Open`
- **Random & Linear Algebra Basics:** `np.random.default_rng()`, dot product (`@` / `np.dot`), matrix transpose `🟡 Open`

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
- **NumPy-to-Pandas Feature Prep:** Normalize/standardize numeric columns using NumPy broadcasting and engineer new features inside a Pandas DataFrame `🟡 Open`

---

[⬅ Back to Roadmap](../README.md)
