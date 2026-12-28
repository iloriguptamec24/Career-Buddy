## Deep Learning Details (PyTorch)

![Deep Learning Lifecycle](../assets/DeepLearning.svg)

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
