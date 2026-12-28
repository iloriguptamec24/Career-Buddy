from pathlib import Path
import re

BOOKS_DIR = Path("01-career-book")
NOTES_DIR = BOOKS_DIR / "notes"
README_PATH = Path("README.md")

START_MARKER = "<!-- DASHBOARD_START -->"
END_MARKER = "<!-- DASHBOARD_END -->"

# Ordered roadmap mapping: (filename, topic_number, display_title, notes_folder)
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


def collect_all_book_pages() -> list[dict]:
    """Collects all 6-digit handwritten note pages across all topic folders + others."""
    pages = []
    folders = [folder for _, _, _, folder in TOPIC_ORDER] + ["others"]
    for folder in folders:
        tdir = NOTES_DIR / folder
        if not tdir.exists():
            continue
        for p in sorted(tdir.glob("*.md")):
            if re.fullmatch(r"\d{6}\.md", p.name):
                pages.append({
                    "code": p.stem,
                    "folder": folder,
                    "md_path": p,
                })
    return sorted(pages, key=lambda x: x["code"])


def get_topic_notes_info(folder: str | None) -> tuple[int, Path | None]:
    """Returns (note_count, first_note_md_path) for a given topic folder."""
    if not folder:
        return 0, None
    note_dir = NOTES_DIR / folder
    if not note_dir.exists():
        return 0, None
    note_pages = sorted(p for p in note_dir.glob("*.md") if re.fullmatch(r"\d{6}\.md", p.name))
    if not note_pages:
        return 0, None
    return len(note_pages), note_pages[0]


def scan_files() -> str:
    rows = []
    totals = {"open": 0, "in_progress": 0, "done": 0}
    total_notes = 0
    seen = set()

    def process_file(md_file: Path, num_label: str, title: str, folder: str | None):
        nonlocal total_notes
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

        notes_count, first_note = get_topic_notes_info(folder)
        total_notes += notes_count
        if notes_count > 0 and first_note:
            notes_cell = f"[📖 {notes_count}]({first_note.as_posix()})"
        else:
            notes_cell = "0"

        pct = round((counts["done"] / total) * 100)
        rows.append(
            f"| {num_label} | [{title}]({BOOKS_DIR.name}/{md_file.name}) | {total} | "
            f"{counts['open']} | {counts['in_progress']} | {counts['done']} | {notes_cell} | "
            f"`{make_progress_bar(pct)}` {pct}% |"
        )

    # 1. Process mapped roadmap topics in order 1 -> 10
    for filename, num, title, folder in TOPIC_ORDER:
        seen.add(filename)
        process_file(BOOKS_DIR / filename, str(num), title, folder)

    # 2. Catch any extra .md files added later in 01-career-book/
    for md_file in sorted(BOOKS_DIR.glob("*.md")):
        if md_file.name not in seen:
            fallback_title = md_file.stem.replace("-details", "").replace("-", " ").title()
            process_file(md_file, "-", fallback_title, None)

    grand_total = sum(totals.values())
    overall_pct = round((totals["done"] / grand_total) * 100) if grand_total else 0

    all_pages = collect_all_book_pages()
    first_page_link = (
        f"[▶ Start Reading (Page {all_pages[0]['code']})]"
        f"({all_pages[0]['md_path'].as_posix()})"
        if all_pages
        else "*No notes uploaded yet*"
    )

    book_banner = "\n".join([
        "> **📚 Read Handwritten Notes Book:** "
        f"[📖 Open Master Book Index]({BOOKS_DIR.name}/notes/BOOK_INDEX.md) "
        f"&nbsp;|&nbsp; {first_page_link} "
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
    return f"{book_banner}\n{table}"


def update_readme(dashboard_md: str):
    readme = README_PATH.read_text(encoding="utf-8") if README_PATH.exists() else "# Career-Buddy\n"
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