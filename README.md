# Career-Buddy

A structured **Career Playbook & AI/ML Learning Roadmap** featuring interactive visual workflows, step-by-step topic guides, and practical mini-projects.

---
## Progress Dashboard

<!-- DASHBOARD_START -->

> **📚 Read Handwritten Notes Book:** [📖 Open Master Book Index](01-career-book/notes/BOOK_INDEX.md) &nbsp;|&nbsp; [▶ Start Reading (Page 045902)](01-career-book/notes/sql-dbs/045902.md) &nbsp;|&nbsp; **123 page(s)**

| # | Topic | Total | 🟡 Open | 🔵 In Progress | 🟢 Done | 📓 Notes | Progress |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | [Python](01-career-book/python-details.md) | 14 | 6 | 1 | 7 | [📖 19](01-career-book/notes/python/046054.md) | `█████░░░░░` 50% |
| 2 | [OOPs](01-career-book/oops-details.md) | 14 | 14 | 0 | 0 | [📖 5](01-career-book/notes/oops/046073.md) | `░░░░░░░░░░` 0% |
| 3 | [NumPy & Pandas](01-career-book/numpy-pandas-details.md) | 19 | 19 | 0 | 0 | [📖 38](01-career-book/notes/numpy-pandas/046078.md) | `░░░░░░░░░░` 0% |
| 4 | [Matplotlib & Seaborn](01-career-book/matplotlib-seaborn-details.md) | 17 | 17 | 0 | 0 | [📖 19](01-career-book/notes/matplotlib-seaborn/046121.md) | `░░░░░░░░░░` 0% |
| 5 | [SQL & DBs](01-career-book/sql-dbs-details.md) | 18 | 18 | 0 | 0 | [📖 37](01-career-book/notes/sql-dbs/045902.md) | `░░░░░░░░░░` 0% |
| 6 | [Deep Learning (PyTorch)](01-career-book/ml-dl-details.md) | 19 | 19 | 0 | 0 | 0 | `░░░░░░░░░░` 0% |
| 7 | [Machine Learning](01-career-book/machine-learning-details.md) | 15 | 15 | 0 | 0 | 0 | `░░░░░░░░░░` 0% |
| 8 | [Git & GitHub](01-career-book/git-github-details.md) | 19 | 19 | 0 | 0 | 0 | `░░░░░░░░░░` 0% |
| 9 | [LLMs, RAG & Vector DBs](01-career-book/llms-rag-vectordbs-details.md) | 15 | 15 | 0 | 0 | 0 | `░░░░░░░░░░` 0% |
| 10 | [Agents, Evals, MCP & MLOps](01-career-book/agents-evals-mcp-mlops-details.md) | 22 | 22 | 0 | 0 | 0 | `░░░░░░░░░░` 0% |
| - | **Total** | **172** | **164** | **1** | **7** | **118** | `░░░░░░░░░░` **4%** |

<!-- DASHBOARD_END -->
## AI/ML Complete Roadmap (Click Any Box for Details)

![AI/ML Complete Roadmap](assets/roadmap.svg)

| Stage | Topics |
| :--- | :--- |
| **A. Foundations** | [1. Python](01-career-book/python-details.md) • [2. OOPs](01-career-book/oops-details.md) • [3. NumPy & Pandas](01-career-book/numpy-pandas-details.md) • [4. Matplotlib & Seaborn](01-career-book/matplotlib-seaborn-details.md) |
| **B. Core & Modeling** | [5. SQL & DBs](01-career-book/sql-dbs-details.md) • [6. Deep Learning (PyTorch)](01-career-book/ml-dl-details.md) • [7. Machine Learning](01-career-book/machine-learning-details.md) • [8. Git & GitHub](01-career-book/git-github-details.md) |
| **C. GenAI & Advanced** | [9. LLMs, RAG & Vector DBs](01-career-book/llms-rag-vectordbs-details.md) • [10. Agents, Evals, MCP & MLOps](01-career-book/agents-evals-mcp-mlops-details.md) |

<details>
<summary>🔀 View Interactive Mermaid Diagram (GitHub Only)</summary>

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'fontSize': '12px' }, 'flowchart': { 'nodeSpacing': 18, 'rankSpacing': 26, 'padding': 6, 'wrappingWidth': 120 }}}%%
flowchart TB
    Goal{"Choose Your 'Role'"}
    Goal -->|Data Science| R1
    Goal -->|AI Eng| R2

    subgraph R1["<b>A. Foundations</b>"]
        direction LR
        S1["1. Python"] --- S2["2. OOPs"] --- S3["3. NumPy &<br/>Pandas"] --- S4["4. Matplotlib &<br/>Seaborn"]
    end

    subgraph R2["<b>B. Core & Modeling</b>"]
        direction LR
        S5["5. SQL &<br/>DBs"] --- S6["6. Deep Learning<br/>Sklearn/PyTorch"] --- S7["7. Machine<br/>Learning"] --- S8["8. Git &<br/>GitHub"]
    end

    subgraph R3["<b>C. GenAI & Advanced</b>"]
        direction LR
        S9["9. LLMs, RAG<br/>& Vector DBs"] --- S10["10. Agents, Evals,<br/>MCP & MLOps"]
    end

    R1 --- R2
    R2 --- R3

    %% Clickable GitHub Links
    click S1 "[https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/python-details.md](https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/python-details.md)" "Open Python Topics"
    click S2 "[https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/oops-details.md](https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/oops-details.md)" "Open OOPs Topics"
    click S3 "[https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/numpy-pandas-details.md](https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/numpy-pandas-details.md)" "Open NumPy & Pandas Topics"
    click S4 "[https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/matplotlib-seaborn-details.md](https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/matplotlib-seaborn-details.md)" "Open Matplotlib & Seaborn Topics"
    click S5 "[https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/sql-dbs-details.md](https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/sql-dbs-details.md)" "Open SQL & DBs Topics"
    click S6 "[https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/ml-dl-details.md](https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/ml-dl-details.md)" "Open ML & DL Topics"
    click S7 "[https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/machine-learning-details.md](https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/machine-learning-details.md)" "Open Machine Learning Topics"
    click S8 "[https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/git-github-details.md](https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/git-github-details.md)" "Open Git & GitHub Topics"
    click S9 "[https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/llms-rag-vectordbs-details.md](https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/llms-rag-vectordbs-details.md)" "Open LLMs, RAG & Vector DBs Topics"
    click S10 "[https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/agents-evals-mcp-mlops-details.md](https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/agents-evals-mcp-mlops-details.md)" "Open Agents, Evals, MCP & MLOps Topics"
```

</details>
