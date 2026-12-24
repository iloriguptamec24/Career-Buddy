# Progress Dashboard Setup Guide

This guide explains how to set up and maintain the automated **Progress Dashboard** in `README.md`, which scans all `.md` files inside `01-career-book/` and tracks topic-wise counts for `🟡 Open`, `🔵 In Progress`, and `🟢 Done`.

---

## 1. Repository File Structure

Ensure these files exist at the paths below:

```text
Career-Buddy/
├── .github/
│   └── workflows/
│       └── update-dashboard.yml   # Automates dashboard updates on push
├── 01-career-book/                # All roadmap topic .md files
├── scripts/
│   └── update_dashboard.py        # Scans .md files & updates README.md
├── DASHBOARD_SETUP.md             # This setup guide
└── README.md                      # Contains DASHBOARD_START / END markers
```

---

## 2. Add Markers to `README.md`

Add this section wherever you want the progress table to appear in your root `README.md`:

```markdown
## Progress Dashboard

<!-- DASHBOARD_START -->
<!-- DASHBOARD_END -->
```

> **Note:** Do not remove or rename the `<!-- DASHBOARD_START -->` and `<!-- DASHBOARD_END -->` comments. The script replaces everything between them on each run.

---

## 3. Create `scripts/update_dashboard.py`

Create the `scripts/` folder and save the following script as `scripts/update_dashboard.py`:

```python
from pathlib import Path
import re

BOOKS_DIR = Path("01-career-book")
README_PATH = Path("README.md")

START_MARKER = "<!-- DASHBOARD_START -->"
END_MARKER = "<!-- DASHBOARD_END -->"

# Ordered roadmap mapping: (filename, topic_number, display_title)
TOPIC_ORDER = [
    ("python-details.md", 1, "Python"),
    ("oops-details.md", 2, "OOPs"),
    ("numpy-pandas-details.md", 3, "NumPy & Pandas"),
    ("matplotlib-seaborn-details.md", 4, "Matplotlib & Seaborn"),
    ("sql-dbs-details.md", 5, "SQL & DBs"),
    ("ml-dl-details.md", 6, "Deep Learning (PyTorch)"),
    ("machine-learning-details.md", 7, "Machine Learning"),
    ("git-github-details.md", 8, "Git & GitHub"),
    ("llms-rag-vectordbs-details.md", 9, "LLMs, RAG & Vector DBs"),
    ("agents-evals-mcp-mlops-details.md", 10, "Agents, Evals, MCP & MLOps"),
]

STATUS_PATTERNS = {
    "open": re.compile(r"🟡\s*Open", re.IGNORECASE),
    "in_progress": re.compile(r"🔵\s*In Progress", re.IGNORECASE),
    "done": re.compile(r"🟢\s*Done", re.IGNORECASE),
}


def make_progress_bar(pct: int, length: int = 10) -> str:
    filled = round((pct / 100) * length)
    return "█" * filled + "░" * (length - filled)


def scan_files():
    rows = []
    totals = {"open": 0, "in_progress": 0, "done": 0}
    seen = set()

    def process_file(md_file: Path, num_label: str, title: str):
        if not md_file.exists():
            return
        content = md_file.read_text(encoding="utf-8")
        counts = {k: 0 for k in STATUS_PATTERNS}

        for line in content.splitlines():
            if not line.lstrip().startswith(("-", "*")):
                continue
            for key, pattern in STATUS_PATTERNS.items():
                if pattern.search(line):
                    counts[key] += 1
                    break

        total = sum(counts.values())
        if total == 0:
            return

        for k in totals:
            totals[k] += counts[k]

        pct = round((counts["done"] / total) * 100)
        rows.append(
            f"| {num_label} | [{title}]({BOOKS_DIR.name}/{md_file.name}) | {total} | "
            f"{counts['open']} | {counts['in_progress']} | {counts['done']} | "
            f"`{make_progress_bar(pct)}` {pct}% |"
        )

    # 1. Process mapped roadmap topics in order 1 -> 10
    for filename, num, title in TOPIC_ORDER:
        seen.add(filename)
        process_file(BOOKS_DIR / filename, str(num), title)

    # 2. Catch any extra .md files added later in 01-career-book/
    for md_file in sorted(BOOKS_DIR.glob("*.md")):
        if md_file.name not in seen:
            fallback_title = md_file.stem.replace("-details", "").replace("-", " ").title()
            process_file(md_file, "-", fallback_title)

    grand_total = sum(totals.values())
    overall_pct = round((totals["done"] / grand_total) * 100) if grand_total else 0

    table = [
        "| # | Topic | Total | 🟡 Open | 🔵 In Progress | 🟢 Done | Progress |",
        "| :---: | :--- | :---: | :---: | :---: | :---: | :--- |",
        *rows,
        f"| - | **Total** | **{grand_total}** | **{totals['open']}** | "
        f"**{totals['in_progress']}** | **{totals['done']}** | "
        f"`{make_progress_bar(overall_pct)}` **{overall_pct}%** |",
    ]
    return "\n".join(table)


def update_readme(dashboard_md: str):
    readme = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        re.DOTALL,
    )
    replacement = f"{START_MARKER}\n\n{dashboard_md}\n\n{END_MARKER}"

    if pattern.search(readme):
        updated = pattern.sub(replacement, readme)
    else:
        updated = readme.rstrip() + f"\n\n## Progress Dashboard\n\n{replacement}\n"

    README_PATH.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    update_readme(scan_files())
```

---

## 4. Automate with GitHub Actions

Save the following file as `.github/workflows/update-dashboard.yml`:

```yaml
name: Update Progress Dashboard

on:
  push:
    branches: [main]
    paths:
      - "01-career-book/*.md"
      - "scripts/update_dashboard.py"
  workflow_dispatch:

permissions:
  contents: write

jobs:
  update-dashboard:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Run dashboard script
        run: python scripts/update_dashboard.py

      - name: Commit updated README
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git diff --quiet README.md || (git add README.md && git commit -m "chore: update progress dashboard" && git push)
```

---

## 5. How to Use & Update Statuses

1. **Tag Formatting:** End each bullet item in `01-career-book/*.md` with one of these three tags:
   - `` `🟡 Open` ``
   - `` `🔵 In Progress` ``
   - `` `🟢 Done` ``
2. **Automatic Updates:** Commit and push any change in `01-career-book/` to `main`. GitHub Actions will run `scripts/update_dashboard.py` and auto-commit the updated table in `README.md`.
3. **Manual Run (Local):**
   ```bash
   python scripts/update_dashboard.py
   ```
4. **Adding a New Topic File:** Any new `.md` file placed inside `01-career-book/` is automatically picked up at the bottom of the table with `-` as its number. To assign it a fixed position and number, add a tuple `(filename, number, title)` to `TOPIC_ORDER` in `scripts/update_dashboard.py`.
