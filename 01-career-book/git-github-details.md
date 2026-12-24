## Git & GitHub Details (Version Control & Collaboration)

### 1. Git Core Concepts & Local Workflow
- **Version Control Basics:** Working directory, staging area (index), local repository, remote repository `🟡 Open`
- **Starting & Inspecting:** `git init`, `git clone`, `git status`, `git log --oneline --graph`, `git diff` `🟡 Open`
- **Saving Changes:** `git add` (`.`, `-p`), `git commit -m "..."`, writing clear commit messages (Conventional Commits) `🟡 Open`
- **Ignoring Files:** `.gitignore` for secrets (`.env`), virtual environments (`venv/`), large datasets, and model weights (`.pt`, `.pkl`) `🟡 Open`

### 2. Branching, Merging & Undoing Changes
- **Branching:** `git branch`, `git switch -c` / `git checkout -b`, feature branch workflow `🟡 Open`
- **Merging & Rebasing:** `git merge` (fast-forward vs. merge commit), `git rebase` basics, resolving merge conflicts cleanly `🟡 Open`
- **Undoing Mistakes:** `git restore`, `git reset` (`--soft`, `--mixed`, `--hard`), `git revert` (safe for shared branches), `git stash` / `git stash pop` `🟡 Open`
- **Tagging Releases:** `git tag -a v1.0 -m "..."` for versioning models and project milestones `🟡 Open`

### 3. GitHub Collaboration & Portfolio Best Practices
- **Remotes & Syncing:** `git remote -v`, `git push -u origin <branch>`, `git pull`, `git fetch` `🟡 Open`
- **Pull Requests & Code Reviews:** Opening PRs, linking Issues, reviewing diffs, squash-and-merge, keeping PRs small and focused `🟡 Open`
- **Project Documentation:** Writing a strong `README.md` (overview, setup, architecture diagram, screenshots), Markdown formatting, Mermaid diagrams `🟡 Open`
- **Forking & Open Source:** Fork → clone → feature branch → PR workflow, keeping forks synced with `upstream` `🟡 Open`

### 4. Automation, Security & AI/ML Repo Essentials
- **Secrets & Security:** Never committing API keys/passwords; using `.env.example`, GitHub **Secrets & Variables**, and secret scanning `🟡 Open`
- **GitHub Actions (Intro):** Basic `.github/workflows/*.yml` for linting, running tests, or scheduled scripts on push/PR `🟡 Open`
- **Large Files in AI/ML:** Why Git isn't for large datasets/models; intro to **Git LFS** (or Hugging Face Hub / cloud storage) `🟡 Open`
- **GitHub Pages & Codespaces:** Publishing documentation/career books via GitHub Pages; running reproducible dev environments in Codespaces `🟡 Open`

### 5. Practical Mini-Projects (Build Without AI Help)
- **Portfolio Repo Makeover:** Create a clean repository with a `.gitignore`, structured folders (`src/`, `data/`, `notebooks/`, `tests/`), a polished `README.md`, and a Mermaid architecture diagram `🟡 Open`
- **Simulated Conflict & Recovery Drill:** Create two branches modifying the same line, trigger a merge conflict, resolve it manually, and practice `git revert` vs. `git stash` `🟡 Open`
- **Automated CI Check:** Add a minimal GitHub Actions workflow that automatically runs Python syntax/lint checks (`flake8`/`ruff`) or `pytest` on every push `🟡 Open`

---

[⬅ Back to Roadmap](../README.md)
