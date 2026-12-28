
[⬅ Back to Roadmap](../README.md)

## Agents, Evals, MCP & MLOps Details (Advanced AI Engineering)

### Side-by-Side Video Reference (Apna College vs. CampusX) 

| Topic | Apna College | CampusX |
| :--- | :--- | :--- |
| **Agentic AI & Orchestration (LangGraph)** | <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=4254s" target="_blank" rel="noopener noreferrer">AI Agent (1:10:54)</a> | <a href="http://www.youtube.com/watch?v=31qyMKNB2RA" target="_blank" rel="noopener noreferrer">LangChain vs. LangGraph (State, HITL & Workflows)</a> \| <a href="http://www.youtube.com/watch?v=Ou_v9lk0rxg" target="_blank" rel="noopener noreferrer">Planning & Orchestrator-Worker Agent Project</a> |
| **MCP (Model Context Protocol)** | <a href="https://www.youtube.com/watch?v=bZxAKA69xqg&t=3690s" target="_blank" rel="noopener noreferrer">Model Context Protocol (1:01:30)</a> | *(See official <a href="https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro" target="_blank" rel="noopener noreferrer">MCP Docs</a> or <a href="http://www.youtube.com/watch?v=dIb-DujRNEo&t=6762s" target="_blank" rel="noopener noreferrer">Krish Naik: MCP Server from Scratch (1:52:4


### 1. Agentic AI Fundamentals
- **Agents vs. Workflows:** Deterministic chains/pipelines vs. autonomous agents that plan, act, observe, and iterate `🟡 Open`
- **Tool Use & Function Calling:** Defining typed tool schemas, parameter validation, handling tool errors, and retry logic `🟡 Open`
- **Agentic Patterns:** ReAct (Reason + Act), reflection/self-critique, planning & decomposition, human-in-the-loop (HITL) approvals `🟡 Open`
- **Memory & State Management:** Short-term conversation buffers, long-term persistent memory, state graphs, and checkpointing `🟡 Open`
- **Multi-Agent Orchestration:** Supervisor/worker routing, specialized sub-agents, and frameworks like **LangGraph**, **CrewAI**, or **AutoGen** `🟡 Open`

### 2. AI Evals & Guardrails
- **Why Evals Matter:** Moving from "vibe checks" to systematic, repeatable testing across golden datasets `🟡 Open`
- **RAG Evaluation Metrics:** Context precision/recall, faithfulness (groundedness), answer relevance (**Ragas**, **DeepEval**, **TruLens**) `🟡 Open`
- **Agent Evaluation:** Tool-call accuracy, task completion rate, trajectory evaluation, step count/latency, and cost per run `🟡 Open`
- **Evaluation Methods:** Deterministic assertions, LLM-as-a-Judge (with rubrics), pairwise comparisons, and regression test suites in CI/CD `🟡 Open`
- **Guardrails & Safety:** Input/output validation, prompt-injection defense, PII redaction, topic restrictions, and structured schema enforcement `🟡 Open`

### 3. MCP (Model Context Protocol)
- **Core Architecture:** How MCP standardizes connecting LLMs/agents to external data sources and tools (**Host**, **Client**, **Server**) `🟡 Open`
- **MCP Primitives:** **Tools** (executable actions), **Resources** (read-only data/files), and **Prompts** (reusable templates) `🟡 Open`
- **Transport & Integration:** `stdio` (local) vs. Streamable HTTP/SSE (remote), authenticating MCP servers, and exposing APIs/DBs safely `🟡 Open`
- **Building Custom MCP Servers:** Creating lightweight Python/TypeScript servers using the official MCP SDK and integrating them into IDEs or agent apps `🟡 Open`

### 4. MLOps, Deployment & Observability
- **Containerization & APIs:** Serving models and AI apps with **FastAPI**, packaging with **Docker**, and basic **Kubernetes** concepts `🟡 Open`
- **Observability & Tracing:** Logging prompts, token usage, latency, tool calls, and traces using **LangSmith**, **Langfuse**, **Arize Phoenix**, or OpenTelemetry `🟡 Open`
- **Model & Prompt Versioning:** Tracking experiments (MLflow / Weights & Biases), versioning prompts alongside code, and managing model registries `🟡 Open`
- **CI/CD & Production Reliability:** Automated eval gates in GitHub Actions, caching, fallbacks across LLM providers, rate-limit handling, and cost monitoring `🟡 Open`

### 5. Practical Mini-Projects (Build Without AI Help)
- **Tool-Using Research Agent:** Build a ReAct or LangGraph agent with web search + file-read tools, memory, and a human-in-the-loop confirmation step `🟡 Open`
- **Automated RAG Eval Harness:** Create a 20–30 question golden dataset and score your RAG pipeline on faithfulness and relevance inside a GitHub Actions workflow `🟡 Open`
- **Custom MCP Server:** Expose a local SQLite database or task tracker as an MCP server with typed tools and connect it to an MCP-compatible client `🟡 Open`
- **Dockerized AI API with Tracing:** Wrap your RAG or agent workflow in FastAPI + Docker and instrument full request tracing and token-cost logging in Langfuse or Arize Phoenix `🟡 Open`

---

[⬅ Back to Roadmap](../README.md)
