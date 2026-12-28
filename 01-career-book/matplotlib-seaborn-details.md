
[⬅ Back to Roadmap](../README.md)

## Matplotlib & Seaborn Details (Data Visualization & EDA)

### Side-by-Side Video Reference (Apna College vs. CampusX)

| Topic | Apna College | CampusX |
| :--- | :--- | :--- |
| **Matplotlib Fundamentals & Plot Types** | <a href="https://www.youtube.com/watch?v=XV-lIaO00H8" target="_blank" rel="noopener noreferrer">Complete Python Learning RoadMap (A to Z)</a> | <a href="https://www.youtube.com/watch?v=XaKn_cKFlSY" target="_blank" rel="noopener noreferrer">Session 23: Plotting using Matplotlib (DSMP)</a> |
| **Advanced Matplotlib (Subplots, Layouts & Styling)** | <a href="https://www.youtube.com/watch?v=8WzSEikpHk8" target="_blank" rel="noopener noreferrer">How to Start AI/ML in 2027?</a> | <a href="https://www.youtube.com/watch?v=XaKn_cKFlSY" target="_blank" rel="noopener noreferrer">DSMP Matplotlib & Styling Series (Session 24)</a> |
| **Seaborn Statistical & Distribution Plots** | <a href="https://www.youtube.com/watch?v=bZxAKA69xqg" target="_blank" rel="noopener noreferrer">AI Complete OneShot Course</a> | <a href="https://www.youtube.com/watch?v=DWVLRhnuGqI" target="_blank" rel="noopener noreferrer">Session 25: Plotting using Seaborn (Part 1)</a> |
| **Seaborn Categorical Plots (Box, Violin, Bar, Swarm)** | <a href="https://www.youtube.com/watch?v=KuWj7_HO6i4" target="_blank" rel="noopener noreferrer">AI Complete RoadMap for 2027</a> | <a href="https://www.youtube.com/watch?v=kLWeKeqc9Ms" target="_blank" rel="noopener noreferrer">Session 26: Plotting using Seaborn (Part 2)</a> |


### 1. Matplotlib Fundamentals
- **Figure & Axes Architecture:** Understanding `fig, ax = plt.subplots()`, object-oriented API vs. `pyplot` (`plt`) state-based API ([📝 046139](notes/matplotlib-seaborn/046139.md)) ([📝 046135](notes/matplotlib-seaborn/046135.md)) ([📝 046134](notes/matplotlib-seaborn/046134.md)) ([📝 046133](notes/matplotlib-seaborn/046133.md)) ([📝 046131](notes/matplotlib-seaborn/046131.md)) ([📝 046128](notes/matplotlib-seaborn/046128.md)) ([📝 046127](notes/matplotlib-seaborn/046127.md)) ([📝 046126](notes/matplotlib-seaborn/046126.md)) ([📝 046125](notes/matplotlib-seaborn/046125.md)) ([📝 046124](notes/matplotlib-seaborn/046124.md)) `🟡 Open`
- **Core Plot Types:** Line plots (`plot()`), scatter plots (`scatter()`), bar/column charts (`bar()`, `barh()`), histograms (`hist()`), box plots (`boxplot()`), pie charts (`pie()`) ([📝 046138](notes/matplotlib-seaborn/046138.md)) `🟡 Open`
- **Customization & Styling:** Titles, axis labels, legends, gridlines, ticks (`xticks`, `yticks`), colors, markers, line styles, and built-in themes (`plt.style.use()`) ([📝 046137](notes/matplotlib-seaborn/046137.md)) `🟡 Open`
- **Annotations & Layout:** Adding text (`ax.text()`), arrows (`ax.annotate()`), reference lines (`axhline()`, `axvline()`), `tight_layout()` / `constrained_layout`, and saving high-res plots (`savefig(..., dpi=300, bbox_inches='tight')`) ([📝 046136](notes/matplotlib-seaborn/046136.md)) `🟡 Open`
- **Subplots & Multi-Panel Figures:** Creating grids (`nrows`, `ncols`), shared axes (`sharex`, `sharey`), and unequal layouts with `GridSpec` `🟡 Open`

### 2. Seaborn Statistical Visualization
- **Distribution Plots:** `histplot()` (with KDE overlay), `kdeplot()`, `ecdfplot()`, `rugplot()` ([📝 046132](notes/matplotlib-seaborn/046132.md)) `🟡 Open`
- **Categorical Plots:** `barplot()`, `countplot()`, `boxplot()`, `violinplot()`, `stripplot()`, `swarmplot()` `🟡 Open`
- **Relational Plots:** `scatterplot()` and `lineplot()` with `hue`, `size`, and `style` encoding ([📝 046129](notes/matplotlib-seaborn/046129.md)) `🟡 Open`
- **Regression & Matrix Plots:** `regplot()`, `lmplot()`, correlation `heatmap()` (with `annot=True`, `cmap`, masking upper triangle), `clustermap()` `🟡 Open`
- **Multi-Plot Grids:** `FacetGrid`, `pairplot()`, `jointplot()` for rapid Exploratory Data Analysis (EDA) `🟡 Open`
- **Themes & Color Palettes:** `sns.set_theme()`, `set_style()`, `set_context()`, sequential/diverging/qualitative palettes (`viridis`, `coolwarm`, `colorblind`), and `despine()` ([📝 046130](notes/matplotlib-seaborn/046130.md)) `🟡 Open`

### 3. Visualization Best Practices for AI/ML & Reporting
- **Choosing the Right Chart:** Comparing categories (bar), trends over time (line), distributions (hist/box/violin), relationships (scatter/heatmap) `🟡 Open`
- **Decluttering & Storytelling:** Removing chartjunk, highlighting key takeaways with color and annotations, starting bar axes at zero `🟡 Open`
- **Combining Matplotlib & Seaborn:** Using Seaborn functions directly inside Matplotlib `ax` objects (`sns.histplot(data=df, x='col', ax=ax)`) for full layout control `🟡 Open`

### 4. Practical Mini-Projects (Build Without AI Help)
- **EDA Visual Report:** Take a clean dataset (e.g., Titanic, Tips, or Housing) and build a 2×2 Matplotlib/Seaborn dashboard showing distributions, outliers, category comparisons, and a correlation heatmap ([📝 046123](notes/matplotlib-seaborn/046123.md)) `🟡 Open`
- **Annotated Trend Chart:** Plot a multi-line time-series chart highlighting peak events, moving averages, and a clean legend, exported as a 300 DPI PNG ([📝 046122](notes/matplotlib-seaborn/046122.md)) `🟡 Open`
- **Pairplot & Feature Selection Summary:** Use `pairplot()` and a masked correlation `heatmap()` to visually identify the strongest predictors before training an ML model ([📝 046121](notes/matplotlib-seaborn/046121.md)) `🟡 Open`

---

[⬅ Back to Roadmap](../README.md)
