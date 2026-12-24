# Career-Buddy

A structured **Career Playbook & AI/ML Learning Roadmap** featuring interactive visual workflows, step-by-step topic guides, and practical mini-projects.

---

## AI/ML Complete Roadmap (Click Any Box for Details)

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'fontSize': '12px' }, 'flowchart': { 'nodeSpacing': 18, 'rankSpacing': 26, 'padding': 6, 'wrappingWidth': 120 }}}%%
flowchart TB
    Goal{"Choose Your 'Role'"}
    Goal ---|Data Science| R1
    Goal ---|AI Eng| R2

    subgraph R1["<b>A. Foundations</b>"]
        direction LR
        S1["1. Python"] --- S2["2. OOPs"] --- S3["3. NumPy &<br/>Pandas"] --- S4["4. Matplotlib &<br/>Seaborn"]
    end

    subgraph R2["<b>B. Core & Modeling</b>"]
        direction LR
        S5["5. SQL &<br/>DBs"] --- S6["6. ML & DL<br/>Sklearn/PyTorch"] --- S7["7. Machine<br/>Learning"] --- S8["8. Git &<br/>GitHub"]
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
