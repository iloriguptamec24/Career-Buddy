
[⬅ Back to Roadmap](../README.md)

## Machine Learning Details (Algorithms, Features & Applied Modeling)

### Side-by-Side Video Reference (Apna College vs. CampusX)

| Topic | Apna College | CampusX |
| :--- | :--- | :--- |
| **ML Fundamentals & Roadmap** | <a href="https://www.youtube.com/watch?v=1vsmaEfbnoE" target="_blank" rel="noopener noreferrer">Detailed Roadmap for Machine Learning</a> \| <a href="https://www.youtube.com/watch?v=KuWj7_HO6i4" target="_blank" rel="noopener noreferrer">AI Complete RoadMap for 2027</a> | <a href="https://www.youtube.com/watch?v=ZftI2fEz0Fw" target="_blank" rel="noopener noreferrer">What is Machine Learning? (100 Days of ML)</a> |
| **Math, Probability & Statistics** | <a href="https://www.youtube.com/watch?v=8WzSEikpHk8" target="_blank" rel="noopener noreferrer">How to Start AI/ML in 2027?</a> | <a href="https://www.youtube.com/@campusx-official/playlists" target="_blank" rel="noopener noreferrer">Probability Basics & Advance Statistics Playlists</a> |
| **Core ML Lifecycle, Algorithms & Projects** | <a href="https://www.youtube.com/watch?v=bZxAKA69xqg" target="_blank" rel="noopener noreferrer">AI Complete OneShot Course</a> | <a href="https://learnwith.campusx.in/courses/100-Days-of-Machine-Learning-YouTube-1763210027804-6918732bee601b12112865e6" target="_blank" rel="noopener noreferrer">100 Days of Machine Learning (Full Curriculum & Videos)</a> |


![Machine Learning Lifecycle](../assets/ml-lifecycle.png)

### 1. Math & Statistical Foundations for ML
- **Linear Algebra & Calculus Basics:** Vectors, matrices, dot products, eigenvalues/eigenvectors (for PCA), gradients, and partial derivatives `🟡 Open`
- **Probability & Statistics:** Mean, variance, standard deviation, distributions (Normal, Binomial, Poisson), Bayes' theorem, p-values, and confidence intervals `🟡 Open`

### 2. Core Problem Framing & Data Preparation
- **Problem Formulation:** Defining target variables, baselines, and aligning ML metrics with business KPIs `🟡 Open`
- **Data Quality & Splitting:** Handling missing data, outlier detection (IQR, Z-score), leakage-free train/validation/test splits, and time-series splits (`TimeSeriesSplit`) `🟡 Open`
- **Feature Engineering:** Interaction features, binning, date/time features, target encoding, TF-IDF for text, and dimensionality reduction (PCA, UMAP) `🟡 Open`

### 3. Classical & Ensemble Algorithms (Deep Dive)
- **Linear Models:** Linear, Ridge, Lasso, ElasticNet, Logistic Regression (coefficients, odds ratios, regularization intuition) `🟡 Open`
- **Distance & Margin Models:** k-NN, SVM (kernel trick: linear, RBF) `🟡 Open`
- **Tree-Based & Boosting Models:** Decision Trees (Gini/Entropy), Random Forest (Bagging), AdaBoost, Gradient Boosting (**XGBoost, LightGBM, CatBoost**) `🟡 Open`
- **Unsupervised Learning:** K-Means, Hierarchical Clustering, DBSCAN, Isolation Forest (anomaly detection) `🟡 Open`

### 4. Model Validation, Tuning & Interpretability
- **Cross-Validation & Tuning:** Stratified K-Fold, `GridSearchCV`, `RandomizedSearchCV`, Bayesian optimization (**Optuna**) `🟡 Open`
- **Error Analysis & Thresholding:** Residual plots, learning curves, ROC/PR curves, probability calibration, and decision-threshold tuning `🟡 Open`
- **Explainability:** Feature importance (gain/permutation), **SHAP** values (global & local explanations), and LIME `🟡 Open`

### 5. Practical Mini-Projects (Build Without AI Help)
- **Customer Churn Prediction:** End-to-end tabular pipeline comparing Logistic Regression, Random Forest, and XGBoost with SHAP explanations `🟡 Open`
- **Anomaly / Fraud Detection:** Handle severe class imbalance using class weights, PR-AUC evaluation, and threshold tuning `🟡 Open`
- **Demand / Price Forecasting:** Time-series feature engineering (lags, rolling means) evaluated with `TimeSeriesSplit` and RMSE/MAE `🟡 Open`

---

[⬅ Back to Roadmap](../README.md)
