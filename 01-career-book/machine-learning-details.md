## Machine Learning Details (Algorithms, Features & Applied Modeling)

### 1. Math & Statistical Foundations for ML
* **Linear Algebra & Calculus Basics:** Vectors, matrices, dot products, eigenvalues/eigenvectors (for PCA), gradients, and partial derivatives
* **Probability & Statistics:** Mean, variance, standard deviation, distributions (Normal, Binomial, Poisson), Bayes' theorem, p-values, and confidence intervals

### 2. Core Problem Framing & Data Preparation
* **Problem Formulation:** Defining target variables, baselines, and aligning ML metrics with business KPIs
* **Data Quality & Splitting:** Handling missing data, outlier detection (IQR, Z-score), leakage-free train/validation/test splits, and time-series splits (`TimeSeriesSplit`)
* **Feature Engineering:** Interaction features, binning, date/time features, target encoding, TF-IDF for text, and dimensionality reduction (PCA, UMAP)

### 3. Classical & Ensemble Algorithms (Deep Dive)
* **Linear Models:** Linear, Ridge, Lasso, ElasticNet, Logistic Regression (coefficients, odds ratios, regularization intuition)
* **Distance & Margin Models:** k-NN, SVM (kernel trick: linear, RBF)
* **Tree-Based & Boosting Models:** Decision Trees (Gini/Entropy), Random Forest (Bagging), AdaBoost, Gradient Boosting (**XGBoost, LightGBM, CatBoost**)
* **Unsupervised Learning:** K-Means, Hierarchical Clustering, DBSCAN, Isolation Forest (anomaly detection)

### 4. Model Validation, Tuning & Interpretability
* **Cross-Validation & Tuning:** Stratified K-Fold, `GridSearchCV`, `RandomizedSearchCV`, Bayesian optimization (**Optuna**)
* **Error Analysis & Thresholding:** Residual plots, learning curves, ROC/PR curves, probability calibration, and decision-threshold tuning
* **Explainability:** Feature importance (gain/permutation), **SHAP** values (global & local explanations), and LIME

### 5. Practical Mini-Projects (Build Without AI Help)
* **Customer Churn Prediction:** End-to-end tabular pipeline comparing Logistic Regression, Random Forest, and XGBoost with SHAP explanations
* **Anomaly / Fraud Detection:** Handle severe class imbalance using class weights, PR-AUC evaluation, and threshold tuning
* **Demand / Price Forecasting:** Time-series feature engineering (lags, rolling means) evaluated with `TimeSeriesSplit` and RMSE/MAE

---

[⬅ Back to Roadmap](../README.md)
