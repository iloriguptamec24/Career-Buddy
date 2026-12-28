## Deep Learning Details (PyTorch)

<p align="left">
  <img src="../assets/DeepLearning_v2.png" alt="Deep Learning Lifecycle" style="width: 100%; height: auto; display: block;" />
</p>

### Side-by-Side Video Reference (Apna College vs. CampusX)

| Topic | Apna College | CampusX |
| :--- | :--- | :--- |
| **Deep Learning & Neural Networks Intro** | <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=386s" target="_blank" rel="noopener noreferrer">Neural Networks (06:26)</a> | <a href="http://www.youtube.com/watch?v=QZsguRbcOBM" target="_blank" rel="noopener noreferrer">PyTorch for Beginners (Video 1)</a> |
| **Sequence Models & Embeddings** | <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=1533s" target="_blank" rel="noopener noreferrer">Vectors & Embeddings (25:33)</a> | <a href="http://www.youtube.com/watch?v=KiL74WsgxoA&t=3335s" target="_blank" rel="noopener noreferrer">Encoder-Decoder, Embeddings & LSTMs (55:35)</a> |
| **Attention & Transformers** | <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=1819s" target="_blank" rel="noopener noreferrer">Attention (30:19)</a> \| <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=2051s" target="_blank" rel="noopener noreferrer">Transformers (34:11)</a> | <a href="http://www.youtube.com/watch?v=BjRVS2wTtcA" target="_blank" rel="noopener noreferrer">Introduction to Transformers (Part 1)</a> |
| **AI/ML & DL Learning Roadmap** | <a href="http://www.youtube.com/watch?v=KuWj7_HO6i4" target="_blank" rel="noopener noreferrer">AI Complete RoadMap 2027</a> \| <a href="http://www.youtube.com/watch?v=1vsmaEfbnoE" target="_blank" rel="noopener noreferrer">ML Roadmap</a> | <a href="http://www.youtube.com/watch?v=QZsguRbcOBM&t=2992s" target="_blank" rel="noopener noreferrer">PyTorch Plan of Attack (49:52)</a> |

### Machine Learning vs. Deep Learning (Quick Comparison)

| Stage | Machine Learning (ML) | Deep Learning (DL) |
| :--- | :--- | :--- |
| **Data Needed** | Works well on smaller, structured/tabular datasets (CSVs, SQL tables). | Usually needs massive unstructured datasets (images, audio, text, video). |
| **Feature Extraction** | **Manual.** You decide and engineer the useful clues (e.g., binning, target encoding, lag features). | **Automatic.** Neural layers learn features on their own directly from raw data. |
| **Model Selection** | Pick an algorithm (Linear Regression, Random Forest, XGBoost, SVM). | Design a neural network **architecture** (CNN, RNN, Transformer layers & activations). |
| **Training** | Fast; often runs on a standard CPU. | Compute-heavy; relies on **Forward Propagation + Loss + Backpropagation** over many epochs on GPUs/TPUs. |
| **Tuning** | Hyperparameters like tree depth, `k`, regularization strength. | Learning rate, batch size, epochs, dropout, number of layers/neurons. |
| **Explainability** | Easier to interpret (coefficients, SHAP, feature importance). | Harder ("black box"), requires specialized attention/attribution tools. |

---

### 1. Neural Network Foundations
- **Core Concepts:** Perceptrons, Multi-Layer Perceptrons (MLPs), weights & biases, forward propagation, and loss functions (`MSELoss`, `CrossEntropyLoss`, `BCEWithLogitsLoss`) `🟡 Open` — <a href="
