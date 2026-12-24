# Career-Buddy
A practical career playbook and workflow library for data &amp; engineering roles—featuring roadmaps, interview prep, and project templates
```mermaid
flowchart TD
    Start([Start: Define Your 'Why']) --> Goal{Choose Career Track}
    Goal -->|Dedicated AI/ML Career| TrackDec{Target Role?}
    Goal -->|SWE / Resume Projects| AIEngPath[AI Engineering Path]
    Goal -->|Transition / Upskill| TrackDec

    TrackDec -->|Data Science| DSPath[Data Science Path]
    TrackDec -->|AI Engineering| AIEngPath

    subgraph Core["Steps 1–5: Foundations"]
        S1[1. Python Fundamentals\n1–2 Weeks] --> S2[2. OOP Concepts]
        S2 --> S3[3. Data Preprocessing\nNumPy & Pandas]
        S3 --> S4[4. Data Visualization\nMatplotlib & Seaborn]
        S4 --> S5[5. Databases & SQL]
    end

    subgraph ML["Steps 6–7: Modeling & Versioning"]
        S6[6. ML & Deep Learning\nScikit-learn & PyTorch] --> S7[7. Git & GitHub]
    end

    subgraph Adv["Steps 8–9: GenAI & Engineering"]
        S8[8. LLM APIs, RAG,\nEmbeddings & Vector DBs] --> S9[9. Agentic AI, Guardrails,\nEvals, MCP & MLOps]
    end

    DSPath --> S1
    S5 --> S6
    S7 --> S8

    AIEngPath -. Skip Steps 3, 4 & most of 6 .-> S5
    AIEngPath --> S7

    S8 --> Proj[Build 7–10 Practice Projects]
    S9 --> Proj

    Proj --> Final[Deploy Best 2–3 End-to-End\nReal-World Projects on Resume]
    Final --> Apply([Apply: Internships, Jobs,\nHackathons & Open Source])

