# Career-Buddy
A practical career playbook and workflow library for data &amp; engineering roles—featuring roadmaps, interview prep, and project templates
```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'fontSize': '12px' }, 'flowchart': { 'nodeSpacing': 20, 'rankSpacing': 28, 'padding': 6, 'wrappingWidth': 130 }}}%%
flowchart TB
    Start([Define Your 'Why']) --> Goal{Track?}
    Goal -->|Data Science| S1
    Goal -->|AI Eng / Resume| S5

    subgraph R1["1. Foundations"]
        direction LR
        S1[1. Python\n1–2 Wks] --> S2[2. OOP] --> S3[3. NumPy &\nPandas] --> S4[4. Matplotlib &\nSeaborn]
    end

    subgraph R2["2. Core & Modeling"]
        direction LR
        S5[5. SQL &\nDBs] --> S6[6. ML & DL\nSklearn/PyTorch] --> S7[7. Git &\nGitHub]
    end

    subgraph R3["3. GenAI & Advanced"]
        direction LR
        S8[8. LLMs, RAG\n& Vector DBs] --> S9[9. Agents, Evals,\nMCP & MLOps]
    end

    R1 --> R2
    S5 -. AI Eng .-> S7
    R2 --> R3

    R3 --> Proj[7–10 Practice Projects]
    Proj --> Final[Deploy Top 2–3\nReal-World Projects]
    Final --> Apply([Jobs, Internships &\nOpen Source])
