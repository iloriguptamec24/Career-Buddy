
[⬅ Back to Roadmap](../README.md)

## Deep Learning Details (PyTorch)

### Side-by-Side Video Reference (Apna College vs. CampusX)

| Topic | Apna College | CampusX |
| :--- | :--- | :--- |
| **Deep Learning & Neural Networks Intro** | <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=386s" target="_blank" rel="noopener noreferrer">Neural Networks (06:26)</a> | <a href="http://www.youtube.com/watch?v=QZsguRbcOBM" target="_blank" rel="noopener noreferrer">PyTorch for Beginners (Video 1)</a> |
| **Sequence Models & Embeddings** | <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=1533s" target="_blank" rel="noopener noreferrer">Vectors & Embeddings (25:33)</a> | <a href="http://www.youtube.com/watch?v=KiL74WsgxoA&t=3335s" target="_blank" rel="noopener noreferrer">Encoder-Decoder, Embeddings & LSTMs (55:35)</a> |
| **Attention & Transformers** | <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=1819s" target="_blank" rel="noopener noreferrer">Attention (30:19)</a> \| <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=2051s" target="_blank" rel="noopener noreferrer">Transformers (34:11)</a> | <a href="http://www.youtube.com/watch?v=BjRVS2wTtcA" target="_blank" rel="noopener noreferrer">Introduction to Transformers (Part 1)</a> |
| **AI/ML & DL Learning Roadmap** | <a href="http://www.youtube.com/watch?v=KuWj7_HO6i4" target="_blank" rel="noopener noreferrer">AI Complete RoadMap 2027</a> \| <a href="http://www.youtube.com/watch?v=1vsmaEfbnoE" target="_blank" rel="noopener noreferrer">ML Roadmap</a> | <a href="http://www.youtube.com/watch?v=QZsguRbcOBM&t=2992s" target="_blank" rel="noopener noreferrer">PyTorch Plan of Attack (49:52)</a> |

<p align="left">
  <img src="../assets/DeepLearning_v2.png" alt="Deep Learning Lifecycle" style="width: 100%; height: auto; display: block;" />
</p>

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
- **Core Concepts:** Perceptrons, Multi-Layer Perceptrons (MLPs), weights & biases, forward propagation, and loss functions (`MSELoss`, `CrossEntropyLoss`, `BCEWithLogitsLoss`) `🟡 Open` — <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=145s" target="_blank" rel="noopener noreferrer">Apna College: How AI Learns (02:25)</a> | <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=386s" target="_blank" rel="noopener noreferrer">Neural Networks (06:26)</a>
- **Activation Functions:** `ReLU`, `LeakyReLU`, `Sigmoid`, `Tanh`, `Softmax`, `GELU`, and vanishing/exploding gradient intuition `🟡 Open`
- **Backpropagation & Optimization:** Chain rule intuition, gradient descent variants (`SGD` with momentum, `RMSprop`, `Adam`, `AdamW`), learning rate warmup & schedulers (`StepLR`, `CosineAnnealingLR`) `🟡 Open`
- **Weight Initialization & Stability:** Xavier/Glorot, He/Kaiming initialization, gradient clipping `🟡 Open`

### 2. PyTorch Core & Training Loop
- **Tensors & Devices:** Creating/reshaping `torch.Tensor`, broadcasting, indexing, moving models/data between CPU, CUDA, and MPS (`.to(device)`) `🟡 Open` — <a href="http://www.youtube.com/watch?v=QZsguRbcOBM" target="_blank" rel="noopener noreferrer">CampusX: PyTorch Intro</a>
- **Autograd Engine:** `requires_grad`, computational graphs, `.backward()`, `.detach()`, and `torch.no_grad()` `🟡 Open`
- **Data Pipeline:** Custom `torch.utils.data.Dataset`, `DataLoader` (batching, shuffling, `num_workers`, `collate_fn`), and data augmentation (`torchvision.transforms`) `🟡 Open`
- **Model Building:** Subclassing `nn.Module`, `nn.Sequential`, parameter inspection, writing clean `train()` and `eval()` loops (`optimizer.zero_grad()`, `loss.backward()`, `optimizer.step()`) `🟡 Open`
- **Checkpointing & Mixed Precision:** Saving/loading `state_dict`, resuming training (optimizer + epoch), and faster training with `torch.cuda.amp` (FP16/BF16) `🟡 Open`

### 3. Regularization, Debugging & Training Tricks
- **Preventing Overfitting:** Dropout, BatchNorm vs. LayerNorm, weight decay (L2), label smoothing, and early stopping `🟡 Open`
- **Debugging Neural Networks:** Overfitting a single small batch first, checking tensor shapes, monitoring train vs. validation loss curves, and fixing `NaN` losses `🟡 Open`
- **Experiment Tracking:** Logging losses, metrics, and learning curves with TensorBoard or Weights & Biases (W&B) `🟡 Open`

### 4. Core Deep Learning Architectures
- **CNNs (Computer Vision):** Convolutions, kernels, stride, padding, pooling, ResNet/skip connections, and **transfer learning / fine-tuning** with `torchvision` or `timm` `🟡 Open` — <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=2414s" target="_blank" rel="noopener noreferrer">Apna College: Fine-Tuning (40:14)</a>
- **Sequence Models (NLP & Time Series):** RNNs, vanishing gradients in sequences, LSTMs, GRUs, embeddings (`nn.Embedding`), and Seq2Seq basics `🟡 Open` — <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=1533s" target="_blank" rel="noopener noreferrer">Apna College: Embeddings (25:33)</a> | <a href="http://www.youtube.com/watch?v=KiL74WsgxoA" target="_blank" rel="noopener noreferrer">CampusX: Encoder-Decoder</a>
- **Transformers & Attention:** Scaled dot-product self-attention, multi-head attention, positional encoding, encoder-only vs. decoder-only vs. encoder-decoder architectures `🟡 Open` — <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=1819s" target="_blank" rel="noopener noreferrer">Apna College: Attention (30:19)</a> | <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=2051s" target="_blank" rel="noopener noreferrer">Transformers (34:11)</a> | <a href="http://www.youtube.com/watch?v=BjRVS2wTtcA" target="_blank" rel="noopener noreferrer">CampusX: Transformers Pt 1</a>
- **Generative Models (Intro):** Autoencoders, VAEs, and Diffusion models (high-level intuition) `🟡 Open` — <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=901s" target="_blank" rel="noopener noreferrer">Apna College: LLMs (15:01)</a>

### 5. Practical Mini-Projects (Build Without AI Help)
- **Custom PyTorch Tabular/Image Classifier:** Build a model from scratch with a custom `Dataset`/`DataLoader`, validation loop, learning rate scheduler, and saved `state_dict` `🟡 Open`
- **Transfer Learning Image Classifier:** Fine-tune a pretrained ResNet/EfficientNet on a custom image dataset using data augmentation and mixed precision `🟡 Open`
- **Mini Text Classifier (LSTM or Transformer):** Tokenize a text dataset, build an `nn.Embedding` + LSTM or small Transformer encoder in PyTorch, and track train/val accuracy and loss `🟡 Open`

---

[⬅ Back to Roadmap](../README.md)
