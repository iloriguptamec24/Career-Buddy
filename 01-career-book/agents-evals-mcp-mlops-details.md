## Agents, Evals, MCP & MLOps Details (Advanced AI Engineering)

### 1. Agentic AI Fundamentals
* **Agents vs. Workflows:** Deterministic chains/pipelines vs. autonomous agents that plan, act, observe, and iterate
* **Tool Use & Function Calling:** Defining typed tool schemas, parameter validation, handling tool errors, and retry logic
* **Agentic Patterns:** ReAct (Reason + Act), reflection/self-critique, planning & decomposition, human-in-the-loop (HITL) approvals
* **Memory & State Management:** Short-term conversation buffers, long-term persistent memory, state graphs, and checkpointing
* **Multi-Agent Orchestration:** Supervisor/worker routing, specialized sub-agents, and frameworks like **LangGraph**, **CrewAI**, or **AutoGen**

### 2. AI Evals & Guardrails
* **Why Evals Matter:** Moving from "vibe checks" to systematic, repeatable testing across golden datasets
* **RAG Evaluation Metrics:** Context precision/recall, faithfulness (groundedness), answer relevance (**Ragas**, **DeepEval**, **TruLens**)
* **Agent Evaluation:** Tool-call accuracy, task completion rate, trajectory evaluation, step count/latency, and cost per run
* **Evaluation Methods:** Deterministic assertions, LLM-as-a-Judge (with rubrics), pairwise comparisons, and regression test suites in CI/CD
* **Guardrails & Safety:** Input/output validation, prompt-injection defense, PII redaction, topic restrictions, and structured schema enforcement

### 3. MCP (Model Context Protocol)
* **Core Architecture:** How MCP standardizes connecting LLMs/agents to external data sources and tools (**Host**, **Client**, **Server**)
* **MCP Primitives:** **Tools** (executable actions), **Resources** (read-only data/files), and **Prompts** (reusable templates)
* **Transport & Integration:** `stdio` (local) vs. Streamable HTTP/SSE (remote), authenticating MCP servers, and exposing APIs/DBs safely
* **Building Custom MCP Servers:** Creating lightweight Python/TypeScript servers using the official MCP SDK and integrating them into IDEs or agent apps

### 4. MLOps, Deployment & Observability
* **Containerization & APIs:** Serving models and AI apps with **FastAPI**, packaging with **Docker**, and basic **Kubernetes** concepts
* **Observability & Tracing:** Logging prompts, token usage, latency, tool calls, and traces using **LangSmith**, **Langfuse**, **Arize Phoenix**, or OpenTelemetry
* **Model & Prompt Versioning:** Tracking experiments (MLflow / Weights & Biases), versioning prompts alongside code, and managing model registries
* **CI/CD & Production Reliability:** Automated eval gates in GitHub Actions, caching, fallbacks across LLM providers, rate-limit handling, and cost monitoring

### 5. Practical Mini-Projects (Build Without AI Help)
* **Tool-Using Research Agent:** Build a ReAct or LangGraph agent with web search + file-read tools, memory, and a human-in-the-loop confirmation step
* **Automated RAG Eval Harness:** Create a 20–30 question golden dataset and score your RAG pipeline on faithfulness and relevance inside a GitHub Actions workflow
* **Custom MCP Server:** Expose a local SQLite database or task tracker as an MCP server with typed tools and connect it to an MCP-compatible client
* **Dockerized AI API with Tracing:** Wrap your RAG or agent workflow in FastAPI + Docker and instrument full request tracing and token-cost logging in Langfuse or Arize Phoenix

---

[⬅ Back to Roadmap](../README.md)
