## LLMs, RAG & Vector DBs Details (AI Application Engineering)

### 1. LLM Fundamentals & APIs
- **How LLMs Work (High-Level):** Tokens, tokenization, context windows, temperature / top-p sampling, system vs. user vs. assistant roles `🟡 Open`
- **Working with LLM APIs:** Calling OpenAI, Gemini, or Anthropic APIs via Python SDKs; streaming responses; handling rate limits (429 retries / backoff) and token/cost tracking `🟡 Open`
- **Prompt Engineering:** Zero-shot vs. few-shot prompting, chain-of-thought, structured outputs (JSON mode / Pydantic schemas), function calling / tool use `🟡 Open`
- **Open-Source & Local Models:** Running models via Hugging Face Transformers or Ollama for privacy and cost control `🟡 Open`

### 2. Embeddings & Vector Databases
- **Vector Embeddings:** Converting text/chunks into dense numerical vectors that capture semantic meaning; choosing embedding models `🟡 Open`
- **Similarity Search:** Cosine similarity, dot product, Euclidean (L2) distance, Approximate Nearest Neighbors (HNSW, IVF) `🟡 Open`
- **Vector Databases:** Hands-on with **ChromaDB** (local dev), **FAISS** (in-memory/fast search), **Pinecone** (managed cloud), or **pgvector** (PostgreSQL) `🟡 Open`
- **Metadata & Hybrid Search:** Combining metadata filtering (date, source, category) with semantic vector search and keyword search (BM25) `🟡 Open`

### 3. RAG (Retrieval-Augmented Generation) Pipelines
- **Ingestion Pipeline:** Loading documents (PDF, Markdown, HTML, SQL), cleaning text, and **chunking strategies** (fixed-size with overlap, recursive character splitting, semantic chunking) `🟡 Open`
- **Retrieval & Reranking:** Top-$k$ retrieval, query rewriting, multi-query retrieval, and cross-encoder reranking for higher precision `🟡 Open`
- **Generation & Grounding:** Injecting retrieved context into prompts, enforcing source citations, and handling "I don't know" fallbacks to reduce hallucinations `🟡 Open`
- **Orchestration Frameworks:** Building cleanly with raw Python first, then accelerating with **LangChain** or **LlamaIndex** `🟡 Open`

### 4. Practical Mini-Projects (Build Without AI Help)
- **Chat with Your Docs (Local RAG):** Load PDFs/Markdown files, chunk and embed them into ChromaDB or FAISS, and build a Q&A CLI or Streamlit app with source citations `🟡 Open`
- **Structured JSON Extractor:** Use an LLM API with Pydantic/JSON schema enforcement to extract structured records (company, date, sentiment, key metrics) from raw articles `🟡 Open`
- **Hybrid Search FAQ Bot:** Combine keyword matching + vector similarity + metadata filters on a knowledge base and compare retrieval quality against vector-only search `🟡 Open`

---

[⬅ Back to Roadmap](../README.md)
