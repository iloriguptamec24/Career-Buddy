## Matplotlib & Seaborn Details (Data Visualization & EDA)

### 1. Matplotlib Fundamentals
- **Figure & Axes Architecture:** Understanding `fig, ax = plt.subplots()`, object-oriented API vs. `pyplot` (`plt`) state-based API `🟡 Open`
- **Core Plot Types:** Line plots (`plot()`), scatter plots (`scatter()`), bar/column charts (`bar()`, `barh()`), histograms (`hist()`), box plots (`boxplot()`), pie charts (`pie()`) `🟡 Open`
- **Customization & Styling:** Titles, axis labels, legends, gridlines, ticks (`xticks`, `yticks`), colors, markers, line styles, and built-in themes (`plt.style.use()`) `🟡 Open`
- **Annotations & Layout:** Adding text (`ax.text()`), arrows (`ax.annotate()`), reference lines (`axhline()`, `axvline()`), `tight_layout()` / `constrained_layout`, and saving high-res plots (`savefig(..., dpi=300, bbox_inches='tight')`) `🟡 Open`
- **Subplots & Multi-Panel Figures:** Creating grids (`nrows`, `ncols`), shared axes (`sharex`, `sharey`), and unequal layouts with `GridSpec` `🟡 Open`

### 2. Seaborn Statistical Visualization
- **Distribution Plots:** `histplot()` (with KDE overlay), `kdeplot()`, `ecdfplot()`, `rugplot()` `🟡 Open`
- **Categorical Plots:** `barplot()`, `countplot()`, `boxplot()`, `violinplot()`, `stripplot()`, `swarmplot()` `🟡 Open`
- **Relational Plots:** `scatterplot()` and `lineplot()` with `hue`, `size`, and `style` encoding `🟡 Open`
- **Regression & Matrix Plots:** `regplot()`, `lmplot()`, correlation `heatmap()` (with `annot=True`, `cmap`, masking upper triangle), `clustermap()` `🟡 Open`
- **Multi-Plot Grids:** `FacetGrid`, `pairplot()`, `jointplot()` for rapid Exploratory Data Analysis (EDA) `🟡 Open`
- **Themes & Color Palettes:** `sns.set_theme()`, `set_style()`, `set_context()`, sequential/diverging/qualitative palettes (`viridis`, `coolwarm`, `colorblind`), and `despine()` `🟡 Open`

### 3. Visualization Best Practices for AI/ML & Reporting
- **Choosing the Right Chart:** Comparing categories (bar), trends over time (line), distributions (hist/box/violin), relationships (scatter/heatmap) `🟡 Open`
- **Decluttering & Storytelling:** Removing chartjunk, highlighting key takeaways with color and annotations, starting bar axes at zero `🟡 Open`
- **Combining Matplotlib & Seaborn:** Using Seaborn functions directly inside Matplotlib `ax` objects (`sns.histplot(data=df, x='col', ax=ax)`) for full layout control `🟡 Open`

### 4. Practical Mini-Projects (Build Without AI Help)
- **EDA Visual Report:** Take a clean dataset (e.g., Titanic, Tips, or Housing) and build a 2×2 Matplotlib/Seaborn dashboard showing distributions, outliers, category comparisons, and a correlation heatmap `🟡 Open`
- **Annotated Trend Chart:** Plot a multi-line time-series chart highlighting peak events, moving averages, and a clean legend, exported as a 300 DPI PNG `🟡 Open`
- **Pairplot & Feature Selection Summary:** Use `pairplot()` and a masked correlation `heatmap()` to visually identify the strongest predictors before training an ML model `🟡 Open`

---

[⬅ Back to Roadmap](../README.md)
