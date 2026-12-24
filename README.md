# Career-Buddy
A practical career playbook and workflow library for data &amp; engineering roles—featuring roadmaps, interview prep, and project templates
## AI/ML Roadmap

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
        S5["5. SQL &<br/>DBs"] --- S6["6. ML & DL<br/>Sklearn/PyTorch"] --- S7["7. Git &<br/>GitHub"]
    end

    subgraph R3["<b>C. GenAI & Advanced</b>"]
        direction LR
        S8["8. LLMs, RAG<br/>& Vector DBs"] --- S9["9. Agents, Evals,<br/>MCP & MLOps"]
    end

    R1 --- R2
    R2 --- R3

%% Opens python-details.md when "1. Python" is clicked
    click S1 "./01-career-book/python-details.md" "Open Python Topics"
    click S1 "https://github.com/iloriguptamec24/Career-Buddy/blob/main/01-career-book/python-details.md" "Open Python Topics"
