from pathlib import Path
import re

# ---------- CONFIG ----------
BOOKS_DIR = Path("01-career-book")
NOTES_DIR = BOOKS_DIR / "notes"
README_PATH = Path("README.md")

START_MARKER = "<!-- DASHBOARD_START -->"
END_MARKER = "<!-- DASHBOARD_END -->"

TOPIC_ORDER = [
    ("python-details.md", 1, "Python", "python"),
    ("oops-details.md", 2, "OOPs", "oops"),
    ("numpy-pandas-details.md", 3, "NumPy & Pandas", "numpy-pandas"),
    ("matplotlib-seaborn-details.md", 4, "Matplotlib & Seaborn", "matplotlib-seaborn"),
    ("sql-dbs-details.md", 5, "SQL & DBs", "sql-dbs"),
    ("ml-dl-details.md", 6, "Deep Learning (PyTorch)", "deep-learning"),
    ("machine-learning-details.md", 7, "Machine Learning", "machine-learning"),
    ("git-github-details.md", 8, "Git & GitHub", "git-github"),
    ("llms-rag-vectordbs-details.md", 9, "LLMs, RAG & Vector DBs", "llms-rag-vectordbs"),
    ("agents-evals-mcp-mlops-details.md", 10, "Agents, Evals, MCP & MLOps", "agents-evals-mcp-mlops"),
]

STATUS_PATTERNS = {
    "open": re.compile(r"🟡\s*Open", re.IGNORECASE),
    "in_progress": re.compile(r"🔵\s*In Progress", re.IGNORECASE),
    "done": re.compile(r"🟢\s*Done", re.IGNORECASE),
}


def make_progress_bar(pct: int, length: int = 10) -> str:
    filled = round((pct / 100) * length)
    return "█" * filled + "░" * (length - filled)


def count_file_statuses(md_file: Path) -> dict:
    counts = {k: 0 for k in STATUS_PATTERNS}
    for line in md_file.read_text(encoding="utf-8").splitlines():
        if not line.lstrip().startswith(("-", "*")):
            continue
        for key, pattern in STATUS_PATTERNS.items():
            if pattern.search(line):
                counts[key] += 1
                break
    return counts


def collect_all_book_pages() -> list[Path]:
    pages = []
    if not NOTES_DIR.exists():
        return pages
    for topic_dir in sorted(NOTES_DIR.iterdir()):
        if not topic_dir.is_dir() or topic_dir.name.startswith("."):
            continue
        for p in sorted(topic_dir.glob("*.md")):
            if re.fullmatch(r"\d{6}\.md", p.name):
                pages.append(p)
    return sorted(pages, key=lambda x: x.stem)


def scan_files():
    rows = []
    totals = {"open": 0, "in_progress": 0, "done": 0}
    total_notes = 0

    for filename, num, title, folder in TOPIC_ORDER:
        md_file = BOOKS_DIR / filename
        if not md_file.exists():
            continue
        counts = count_file_statuses(md_file)
        total = sum(counts.values())
        if total == 0:
            continue
        for k in totals:
            totals[k] += counts[k]

        note_dir = NOTES_DIR / folder
        note_pages = (
            sorted(p for p in note_dir.glob("*.md") if re.fullmatch(r"\d{6}\.md", p.name))
            if note_dir.exists()
            else []
        )
        notes_count = len(note_pages)
        total_notes += notes_count
        notes_cell = f"[📖 {notes_count}]({note_pages[0].as_posix()})" if note_pages else "0"

        pct = round((counts["done"] / total) * 100)
        rows.append(
            f"| {num} | [{title}]({BOOKS_DIR.name}/{filename}) | {total} | "
            f"{counts['open']} | {counts['in_progress']} | {counts['done']} | {notes_cell} | "
            f"`{make_progress_bar(pct)}` {pct}% |"
        )

    grand_total = sum(totals.values())
    overall_pct = round((totals["done"] / grand_total) * 100) if grand_total else 0

    all_pages = collect_all_book_pages()
    book_banner = "\n".join([
        "> **📚 Read Handwritten Notes Book:** "
        f"[📖 Open Master Book Index]({BOOKS_DIR.name}/notes/BOOK_INDEX.md) "
        f"&nbsp;|&nbsp; **{len(all_pages)} page(s)**",
        "",
    ])

    table = "\n".join([
        "| # | Topic | Total | 🟡 Open | 🔵 In Progress | 🟢 Done | 📓 Notes | Progress |",
        "| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |",
        *rows,
        f"| - | **Total** | **{grand_total}** | **{totals['open']}** | "
        f"**{totals['in_progress']}** | **{totals['done']}** | **{total_notes}** | "
        f"`{make_progress_bar(overall_pct)}` **{overall_pct}%** |",
    ])

    readme = README_PATH.read_text(encoding="utf-8") if README_PATH.exists() else "# Career-Buddy\n"
    pattern = re.compile(rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}", re.DOTALL)
    replacement = f"{START_MARKER}\n\n{book_banner}\n{table}\n\n{END_MARKER}"
    updated = (
        pattern.sub(replacement, readme)
        if pattern.search(readme)
        else f"{readme.rstrip()}\n\n## Progress Dashboard\n\n{replacement}\n"
    )
    README_PATH.write_text(updated, encoding="utf-8")
    print(f"Updated {README_PATH} — {grand_total} checklist items, {len(all_pages)} note page(s).")


if __name__ == "__main__":
    scan_files()