# Career-Buddy
A practical career playbook and workflow library for data &amp; engineering roles—featuring roadmaps, interview prep, and project templates
```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'fontSize': '12px' }, 'flowchart': { 'nodeSpacing': 18, 'rankSpacing': 26, 'padding': 6, 'wrappingWidth': 120 }}}%%
flowchart TB
    Start([Your 'Role']) --> Goal{Choose?}
    Goal -->|Data Science| R1
    Goal -->|AI Eng| R2

    subgraph R1["<b>A. Foundations</b>"]
        direction LR
        S1["1. Python<br/>1–2 Wks"] --> S2["2. OOP"] --> S3["3. NumPy &<br/>Pandas"] --> S4["4. Matplotlib &<br/>Seaborn"]
    end

    subgraph R2["<b>B. Core & Modeling</b>"]
        direction LR
        S5["5. SQL &<br/>DBs"] --> S6["6. ML & DL<br/>Sklearn/PyTorch"] --> S7["7. Git &<br/>GitHub"]
    end

    subgraph R3["<b>C. GenAI & Advanced</b>"]
        direction LR
        S8["8. LLMs, RAG<br/>& Vector DBs"] --> S9["9. Agents, Evals,<br/>MCP & MLOps"]
    end

    R1 --> R2
    R2 --> R3
    R3 --> Proj["7–10 Practice Projects"]
    Proj --> Final["Deploy Top 2–3<br/>Real-World Projects"]
    Final --> Apply(["Jobs, Internships &<br/>Open Source"])

