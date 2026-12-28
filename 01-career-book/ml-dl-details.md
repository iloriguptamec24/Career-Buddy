## Deep Learning Details (PyTorch)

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
- **Core Concepts:** Perceptrons, Multi-Layer Perceptrons (MLPs), weights & biases, forward propagation, and loss functions (`MSELoss`, `CrossEntropyLoss`, `BCEWithLogitsLoss`) `🟡 Open`
- **Activation Functions:** `ReLU`, `LeakyReLU`, `Sigmoid`, `Tanh`, `Softmax`, `GELU`, and vanishing/exploding gradient intuition `🟡 Open`
- **Backpropagation & Optimization:** Chain rule intuition, gradient descent variants (`SGD` with momentum, `RMSprop`, `Adam`, `AdamW`), learning rate warmup & schedulers (`StepLR`, `CosineAnnealingLR`) `🟡 Open`
- **Weight Initialization & Stability:** Xavier/Glorot, He/Kaiming initialization, gradient clipping `🟡 Open`

### 2. PyTorch Core & Training Loop
- **Tensors & Devices:** Creating/reshaping `torch.Tensor`, broadcasting, indexing, moving models/data between CPU, CUDA, and MPS (`.to(device)`) `🟡 Open`
- **Autograd Engine:** `requires_grad`, computational graphs, `.backward()`, `.detach()`, and `torch.no_grad()` `🟡 Open`
- **Data Pipeline:** Custom `torch.utils.data.Dataset`, `DataLoader` (batching, shuffling, `num_workers`, `collate_fn`), and data augmentation (`torchvision.transforms`) `🟡 Open`
- **Model Building:** Subclassing `nn.Module`, `nn.Sequential`, parameter inspection, writing clean `train()` and `eval()` loops (`optimizer.zero_grad()`, `loss.backward()`, `optimizer.step()`) `🟡 Open`
- **Checkpointing & Mixed Precision:** Saving/loading `state_dict`, resuming training (optimizer + epoch), and faster training with `torch.cuda.amp` (FP16/BF16) `🟡 Open`

### 3. Regularization, Debugging & Training Tricks
- **Preventing Overfitting:** Dropout, BatchNorm vs. LayerNorm, weight decay (L2), label smoothing, and early stopping `🟡 Open`
- **Debugging Neural Networks:** Overfitting a single small batch first, checking tensor shapes, monitoring train vs. validation loss curves, and fixing `NaN` losses `🟡 Open`
- **Experiment Tracking:** Logging losses, metrics, and learning curves with TensorBoard or Weights & Biases (W&B) `🟡 Open`

### 4. Core Deep Learning Architectures
- **CNNs (Computer Vision):** Convolutions, kernels, stride, padding, pooling, ResNet/skip connections, and **transfer learning / fine-tuning** with `torchvision` or `timm` `🟡 Open`
- **Sequence Models (NLP & Time Series):** RNNs, vanishing gradients in sequences, LSTMs, GRUs, embeddings (`nn.Embedding`), and Seq2Seq basics `🟡 Open`
- **Transformers & Attention:** Scaled dot-product self-attention, multi-head attention, positional encoding, encoder-only vs. decoder-only vs. encoder-decoder architectures `🟡 Open`
- **Generative Models (Intro):** Autoencoders, VAEs, and Diffusion models (high-level intuition) `🟡 Open`

### 5. Practical Mini-Projects (Build Without AI Help)
- **Custom PyTorch Tabular/Image Classifier:** Build a model from scratch with a custom `Dataset`/`DataLoader`, validation loop, learning rate scheduler, and saved `state_dict` `🟡 Open`
- **Transfer Learning Image Classifier:** Fine-tune a pretrained ResNet/EfficientNet on a custom image dataset using data augmentation and mixed precision `🟡 Open`
- **Mini Text Classifier (LSTM or Transformer):** Tokenize a text dataset, build an `nn.Embedding` + LSTM or small Transformer encoder in PyTorch, and track train/val accuracy and loss `🟡 Open`

---

[⬅ Back to Roadmap](../README.md)
