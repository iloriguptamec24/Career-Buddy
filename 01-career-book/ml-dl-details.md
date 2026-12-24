## ML & DL Details (Scikit-learn & PyTorch)

### 1. Machine Learning Fundamentals
* **Problem Types:** Supervised (Regression, Classification), Unsupervised (Clustering, Dimensionality Reduction), and Reinforcement Learning basics
* **Data Splitting & Validation:** Train / Validation / Test splits, K-Fold & Stratified K-Fold Cross-Validation, preventing data leakage
* **Bias-Variance Tradeoff:** Underfitting vs. overfitting, learning curves, regularization (L1/Lasso, L2/Ridge, ElasticNet)
* **Feature Engineering & Preprocessing:** Handling missing values, encoding categorical variables (One-Hot, Ordinal), scaling (`StandardScaler`, `MinMaxScaler`), outlier handling

### 2. Core ML Algorithms & Scikit-learn
* **Scikit-learn Workflow:** `fit()`, `transform()`, `predict()`, building reproducible `Pipeline` and `ColumnTransformer` objects
* **Regression & Classification:** Linear Regression, Logistic Regression, k-NN, Support Vector Machines (SVM), Naive Bayes
* **Tree-Based & Ensemble Models:** Decision Trees, Random Forests, Gradient Boosting (XGBoost, LightGBM, CatBoost basics)
* **Unsupervised Learning:** K-Means, DBSCAN, Hierarchical Clustering, PCA (Principal Component Analysis)
* **Hyperparameter Tuning:** `GridSearchCV`, `RandomizedSearchCV`, Optuna basics

### 3. Model Evaluation Metrics
* **Regression Metrics:** MAE, MSE, RMSE, $R^2$ Score
* **Classification Metrics:** Confusion Matrix, Accuracy, Precision, Recall, F1-Score, ROC-AUC, PR-AUC (handling imbalanced classes with class weights / SMOTE)
* **Model Interpretability:** Feature importance, SHAP / LIME basics

### 4. Deep Learning Fundamentals & PyTorch
* **Neural Network Basics:** Perceptrons, layers, weights & biases, activation functions (`ReLU`, `Sigmoid`, `Softmax`, `GELU`), forward propagation, backpropagation, gradient descent (`SGD`, `Adam`, `AdamW`)
* **PyTorch Core:** Tensors (`torch.Tensor`), GPU acceleration (`.to(device)`), `autograd` (`requires_grad`, `.backward()`)
* **Building Models in PyTorch:** `nn.Module`, `Dataset` & `DataLoader`, writing a clean training and evaluation loop (`model.train()`, `model.eval()`, `torch.no_grad()`, `optimizer.zero_grad()`, `loss.backward()`, `optimizer.step()`)
* **Regularization & Training Tricks:** Dropout, BatchNorm / LayerNorm, learning rate schedulers, early stopping, saving/loading checkpoints (`state_dict`)
* **Key Architectures (Intro):** CNNs (Computer Vision / transfer learning with `torchvision`), RNNs/LSTMs (sequences), and Transformers (self-attention basics for LLMs)

### 5. Practical Mini-Projects (Build Without AI Help)
* **End-to-End Tabular ML Pipeline (Scikit-learn):** Build a churn or house-price prediction model using `ColumnTransformer`, `Pipeline`, cross-validation, and XGBoost/Random Forest; log evaluation metrics
* **Custom PyTorch Classifier:** Train an image or tabular neural network from scratch in PyTorch with a custom `Dataset`/`DataLoader`, validation loop, and saved `state_dict`
* **Imbalanced Classification Case Study:** Train a fraud-detection model comparing Accuracy vs. Precision/Recall/PR-AUC and tune the decision threshold

---

[⬅ Back to Roadmap](../README.md)
