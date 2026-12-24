## Deep Learning Details (PyTorch)

### 1. Neural Network Foundations
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Core Concepts:** Perceptrons, Multi-Layer Perceptrons (MLPs), weights & biases, forward propagation, and loss functions (`MSELoss`, `CrossEntropyLoss`, `BCEWithLogitsLoss`)
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Activation Functions:** `ReLU`, `LeakyReLU`, `Sigmoid`, `Tanh`, `Softmax`, `GELU`, and vanishing/exploding gradient intuition
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Backpropagation & Optimization:** Chain rule intuition, gradient descent variants (`SGD` with momentum, `RMSprop`, `Adam`, `AdamW`), learning rate warmup & schedulers (`StepLR`, `CosineAnnealingLR`)
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Weight Initialization & Stability:** Xavier/Glorot, He/Kaiming initialization, gradient clipping

### 2. PyTorch Core & Training Loop
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Tensors & Devices:** Creating/reshaping `torch.Tensor`, broadcasting, indexing, moving models/data between CPU, CUDA, and MPS (`.to(device)`)
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Autograd Engine:** `requires_grad`, computational graphs, `.backward()`, `.detach()`, and `torch.no_grad()`
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Data Pipeline:** Custom `torch.utils.data.Dataset`, `DataLoader` (batching, shuffling, `num_workers`, `collate_fn`), and data augmentation (`torchvision.transforms`)
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Model Building:** Subclassing `nn.Module`, `nn.Sequential`, parameter inspection, writing clean `train()` and `eval()` loops (`optimizer.zero_grad()`, `loss.backward()`, `optimizer.step()`)
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Checkpointing & Mixed Precision:** Saving/loading `state_dict`, resuming training (optimizer + epoch), and faster training with `torch.cuda.amp` (FP16/BF16)

### 3. Regularization, Debugging & Training Tricks
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Preventing Overfitting:** Dropout, BatchNorm vs. LayerNorm, weight decay (L2), label smoothing, and early stopping
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Debugging Neural Networks:** Overfitting a single small batch first, checking tensor shapes, monitoring train vs. validation loss curves, and fixing `NaN` losses
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Experiment Tracking:** Logging losses, metrics, and learning curves with TensorBoard or Weights & Biases (W&B)

### 4. Core Deep Learning Architectures
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **CNNs (Computer Vision):** Convolutions, kernels, stride, padding, pooling, ResNet/skip connections, and **transfer learning / fine-tuning** with `torchvision` or `timm`
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Sequence Models (NLP & Time Series):** RNNs, vanishing gradients in sequences, LSTMs, GRUs, embeddings (`nn.Embedding`), and Seq2Seq basics
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Transformers & Attention:** Scaled dot-product self-attention, multi-head attention, positional encoding, encoder-only vs. decoder-only vs. encoder-decoder architectures
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Generative Models (Intro):** Autoencoders, VAEs, and Diffusion models (high-level intuition)

### 5. Practical Mini-Projects (Build Without AI Help)
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Custom PyTorch Tabular/Image Classifier:** Build a model from scratch with a custom `Dataset`/`DataLoader`, validation loop, learning rate scheduler, and saved `state_dict`
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Transfer Learning Image Classifier:** Fine-tune a pretrained ResNet/EfficientNet on a custom image dataset using data augmentation and mixed precision
- ![Open](https://img.shields.io/badge/Status-Open-yellow) **Mini Text Classifier (LSTM or Transformer):** Tokenize a text dataset, build an `nn.Embedding` + LSTM or small Transformer encoder in PyTorch, and track train/val accuracy and loss

---

[⬅ Back to Roadmap](../README.md)
