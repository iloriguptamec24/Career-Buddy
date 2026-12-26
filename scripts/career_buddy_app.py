from pathlib import Path
import io
import os
import re
import subprocess
import pandas as pd
from PIL import Image, ImageEnhance, ImageOps
import streamlit as st

# ---------- CONFIG ----------
BOOKS_DIR = Path("01-career-book")
NOTES_DIR = BOOKS_DIR / "notes"
README_PATH = Path("README.md")

START_MARKER = "<!-- DASHBOARD_START -->"
END_MARKER = "<!-- DASHBOARD_END -->"

MIN_PAGE = 45800
MAX_PAGE = 55000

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

TOPICS_DROPDOWN = {"Others": (None, "others")}
for filename, num, title, folder in TOPIC_ORDER:
    TOPICS_DROPDOWN[f"{num}. {title}"] = (filename, folder)

STATUS_OPTIONS = ["🟡 Open", "🔵 In Progress", "🟢 Done"]
STATUS_PATTERNS = {
    "open": re.compile(r"🟡\s*Open", re.IGNORECASE),
    "in_progress": re.compile(r"🔵\s*In Progress", re.IGNORECASE),
    "done": re.compile(r"🟢\s*Done", re.IGNORECASE),
}


# ---------- HELPERS ----------
def make_progress_bar(pct: int, length: int = 10) -> str:
    filled = round((pct / 100) * length)
    return "█" * filled + "░" * (length - filled)


def scan_progress() -> tuple[pd.DataFrame, dict]:
    rows = []
    totals = {"open": 0, "in_progress": 0, "done": 0}
    seen = set()

    for filename, num, title, folder in TOPIC_ORDER:
        seen.add(filename)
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
        note_count = (
            len([p for p in note_dir.glob("*.md") if re.fullmatch(r"\d{6}\.md", p.name)])
            if note_dir.exists()
            else 0
        )
        pct = round((counts["done"] / total) * 100)
        rows.append({
            "#": num,
            "Topic": title,
            "File": filename,
            "Total": total,
            "Open": counts["open"],
            "In Progress": counts["in_progress"],
            "Done": counts["done"],
            "Notes": note_count,
            "Progress %": pct,
        })

    return pd.DataFrame(rows), totals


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


def get_checklist_items(md_path: Path) -> list[dict]:
    items = []
    if not md_path.exists():
        return items
    for idx, line in enumerate(md_path.read_text(encoding="utf-8").splitlines()):
        if not line.lstrip().startswith(("-", "*")):
            continue
        m_title = re.search(r"\*\*([^*]+?):\*\*", line)
        title = m_title.group(1).strip() if m_title else line.strip("-* ")[:40]
        status = "🟡 Open"
        if STATUS_PATTERNS["done"].search(line):
            status = "🟢 Done"
        elif STATUS_PATTERNS["in_progress"].search(line):
            status = "🔵 In Progress"
        items.append({"line_idx": idx, "title": title, "status": status, "raw": line})
    return items


def update_line_status(md_path: Path, line_idx: int, new_status: str):
    lines = md_path.read_text(encoding="utf-8").splitlines()
    line = lines[line_idx]
    if re.search(r"`[🟡🔵🟢][^`]*`", line):
        lines[line_idx] = re.sub(r"`[🟡🔵🟢][^`]*`", f"`{new_status}`", line)
    else:
        lines[line_idx] = f"{line.rstrip()} `{new_status}`"
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def sync_readme_dashboard(df: pd.DataFrame, totals: dict):
    rows = []
    for _, r in df.iterrows():
        pct = int(r["Progress %"])
        rows.append(
            f"| {r['#']} | [{r['Topic']}]({BOOKS_DIR.name}/{r['File']}) | {r['Total']} | "
            f"{r['Open']} | {r['In Progress']} | {r['Done']} | "
            f"`{make_progress_bar(pct)}` {pct}% |"
        )
    grand_total = sum(totals.values())
    overall_pct = round((totals["done"] / grand_total) * 100) if grand_total else 0
    table = "\n".join([
        "| # | Topic | Total | 🟡 Open | 🔵 In Progress | 🟢 Done | Progress |",
        "| :---: | :--- | :---: | :---: | :---: | :---: | :--- |",
        *rows,
        f"| - | **Total** | **{grand_total}** | **{totals['open']}** | "
        f"**{totals['in_progress']}** | **{totals['done']}** | "
        f"`{make_progress_bar(overall_pct)}` **{overall_pct}%** |",
    ])
    readme = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}", re.DOTALL)
    replacement = f"{START_MARKER}\n\n{table}\n\n{END_MARKER}"
    updated = pattern.sub(replacement, readme) if pattern.search(readme) else f"{readme.rstrip()}\n\n## Progress Dashboard\n\n{replacement}\n"
    README_PATH.write_text(updated, encoding="utf-8")


def detect_page_number_from_top(image_file) -> str | None:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return None
    try:
        from google import genai
        from google.genai import types

        image_file.seek(0)
        img = Image.open(image_file).convert("RGB")
        image_file.seek(0)

        top_crop = img.crop((0, 0, img.width, int(img.height * 0.22)))
        buf = io.BytesIO()
        top_crop.save(buf, format="JPEG", quality=90)

        client = genai.Client(api_key=api_key)
        prompt = (
            "Look at the top header/corner of this notebook page image. "
            "Extract the 5-to-6 digit page number in the range 045800 to 055000. "
            "Return ONLY the exact 6-digit string (e.g. 045812) if found, or NONE."
        )
        resp = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[types.Part.from_bytes(data=buf.getvalue(), mime_type="image/jpeg"), prompt],
        )
        m = re.search(r"\b0?(45[89]\d{2}|4[6-9]\d{3}|5[0-4]\d{3}|55000)\b", resp.text.strip())
        if m:
            num = int(m.group(0))
            if MIN_PAGE <= num <= MAX_PAGE:
                return f"{num:06d}"
        return None
    except Exception:
        return None


def enhance_and_compress(uploaded_file, out_path: Path, max_width: int, quality: int, grayscale: bool, contrast: float, sharpness: float):
    uploaded_file.seek(0)
    img = ImageOps.exif_transpose(Image.open(uploaded_file).convert("RGB"))
    if img.width > max_width:
        ratio = max_width / img.width
        img = img.resize((max_width, int(img.height * ratio)), Image.Resampling.LANCZOS)
    if grayscale:
        img = ImageOps.grayscale(img)
    img = ImageEnhance.Contrast(img).enhance(contrast)
    img = ImageEnhance.Sharpness(img).enhance(sharpness)
    img.save(out_path, format="JPEG", optimize=True, quality=quality)


def inject_link_into_checklist(md_path: Path, subtopic: str, page_code: str, rel_link: str):
    if not md_path or not md_path.exists():
        return
    lines = md_path.read_text(encoding="utf-8").splitlines()
    link_md = f"([📝 {page_code}]({rel_link}))"
    new_lines = []
    for line in lines:
        if line.lstrip().startswith(("-", "*")) and subtopic.lower() in line.lower() and rel_link not in line:
            line = re.sub(r"(\s*`[🟡🔵🟢].*?`)$", rf" {link_md}\1", line)
        new_lines.append(line)
    md_path.write_text("\n".join(new_lines) + "\n", encoding="utf-8")


def rebuild_topic_book(topic_label: str, folder_name: str, target_md_name: str | None):
    topic_dir = NOTES_DIR / folder_name
    if not topic_dir.exists():
        return
    pages = sorted(p for p in topic_dir.glob("*.md") if re.fullmatch(r"\d{6}\.md", p.name))
    index_rows = []
    for i, page_path in enumerate(pages):
        page_code = page_path.stem
        text = page_path.read_text(encoding="utf-8")
        t_match = re.search(r"^#\s*📓\s*(.+)$", text, re.MULTILINE)
        title = t_match.group(1).strip() if t_match else f"Page {page_code}"
        s_match = re.search(r"maps_to:\s*(.+)", text)
        subtopic = s_match.group(1).strip() if s_match else "General"
        prev_link = f"[⬅ {pages[i - 1].stem}]({pages[i - 1].name}) | " if i > 0 else ""
        next_link = f" | [{pages[i + 1].stem} ➡]({pages[i + 1].name})" if i < len(pages) - 1 else ""
        checklist_link = f" | [Checklist](../../{target_md_name})" if target_md_name else ""
        nav_bar = f"{prev_link}[🏠 Topic Index](README.md) | [📚 Master Book](../BOOK_INDEX.md){checklist_link}{next_link}"
        page_path.write_text(
            f"<!--\ntopic_file: {target_md_name or 'others'}\nmaps_to: {subtopic}\npage_number: {page_code}\n-->\n\n"
            f"# 📓 {title}\n\n{nav_bar}\n\n---\n\n![Page {page_code}](images/{page_code}.jpg)\n\n---\n\n{nav_bar}\n",
            encoding="utf-8",
        )
        index_rows.append(f"| [{page_code}]({page_code}.md) | {subtopic} | {title} |")

    readme_lines = [
        f"# 📓 {topic_label} — Handwritten Notebook",
        "",
        "[📚 Back to Master Book Index](../BOOK_INDEX.md)"
        + (f" | [⬅ Back to Checklist](../../{target_md_name})" if target_md_name else ""),
        "",
        "| Page # | Sub-topic | Title |",
        "| :---: | :--- | :--- |",
        *index_rows,
    ]
    (topic_dir / "README.md").write_text("\n".join(readme_lines) + "\n", encoding="utf-8")


def rebuild_all_books():
    NOTES_DIR.mkdir(parents=True, exist_ok=True)
    sections = [
        "# 📚 Career-Buddy Handwritten Notes Book",
        "",
        "Complete indexed notebook across all topics (pages `045800` – `055000`).",
        "",
        "| Topic | Pages | Index Link |",
        "| :--- | :---: | :--- |",
    ]
    all_pages_rows = []
    for label, (target_md, folder_name) in TOPICS_DROPDOWN.items():
        rebuild_topic_book(label, folder_name, target_md)
        topic_dir = NOTES_DIR / folder_name
        if not topic_dir.exists():
            continue
        pages = sorted(p for p in topic_dir.glob("*.md") if re.fullmatch(r"\d{6}\.md", p.name))
        if not pages:
            continue
        sections.append(f"| {label} | {len(pages)} | [Open Index]({folder_name}/README.md) |")
        for p in pages:
            all_pages_rows.append((p.stem, label, f"{folder_name}/{p.name}"))
    if all_pages_rows:
        sections.extend(["", "## All Pages (Sorted by Page Number)", "", "| Page # | Topic | Link |", "| :---: | :--- | :--- |"])
        for code, label, rel_path in sorted(all_pages_rows, key=lambda x: x[0]):
            sections.append(f"| `{code}` | {label} | [View Page]({rel_path}) |")
    (NOTES_DIR / "BOOK_INDEX.md").write_text("\n".join(sections) + "\n", encoding="utf-8")


# ---------- UI ----------
st.set_page_config(page_title="Career-Buddy Hub", page_icon="📚", layout="wide")
st.title("📚 Career-Buddy Control Center")

tab_dash, tab_check, tab_upload, tab_book, tab_sync = st.tabs([
    "📊 Progress Dashboard",
    "📋 Checklist Editor",
    "📤 Upload Notes",
    "📖 Book Viewer & Index",
    "🔄 Sync & Rebuild",
])

df, totals = scan_progress()
grand_total = sum(totals.values())
overall_pct = round((totals["done"] / grand_total) * 100) if grand_total else 0

# --- TAB 1: PROGRESS DASHBOARD ---
with tab_dash:
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Total Items", grand_total)
    c2.metric("🟡 Open", totals["open"])
    c3.metric("🔵 In Progress", totals["in_progress"])
    c4.metric("🟢 Done", totals["done"])
    c5.metric("Completion", f"{overall_pct}%")

    if not df.empty:
        st.dataframe(df.drop(columns=["File"]), use_container_width=True, hide_index=True)
        st.subheader("Status Breakdown by Topic")
        chart_df = df.set_index("Topic")[["Open", "In Progress", "Done"]]
        st.bar_chart(chart_df)
    else:
        st.info("No checklist files found inside `01-career-book/`.")

# --- TAB 2: CHECKLIST EDITOR ---
with tab_check:
    topic_choice = st.selectbox("Choose Topic", [f"{n}. {t}" for _, n, t, _ in TOPIC_ORDER], key="chk_topic")
    selected_num = int(topic_choice.split(".")[0])
    filename = next(f for f, n, _, _ in TOPIC_ORDER if n == selected_num)
    md_path = BOOKS_DIR / filename

    status_filter = st.multiselect("Filter by Status", STATUS_OPTIONS, default=STATUS_OPTIONS)
    items = [it for it in get_checklist_items(md_path) if it["status"] in status_filter]

    st.caption(f"Editing `{md_path}` — showing {len(items)} item(s)")
    for it in items:
        col_t, col_s, col_b = st.columns([5, 2, 1])
        col_t.markdown(it["raw"])
        new_st = col_s.selectbox(
            "Status",
            STATUS_OPTIONS,
            index=STATUS_OPTIONS.index(it["status"]),
            key=f"st_{filename}_{it['line_idx']}",
            label_visibility="collapsed",
        )
        if col_b.button("Save", key=f"sv_{filename}_{it['line_idx']}"):
            update_line_status(md_path, it["line_idx"], new_st)
            st.success(f"Updated **{it['title']}** → {new_st}")
            st.rerun()

# --- TAB 3: UPLOAD NOTES ---
with tab_upload:
    selected_topic_label = st.selectbox("Select Topic", list(TOPICS_DROPDOWN.keys()), index=0, key="up_topic")
    target_md_name, folder_name = TOPICS_DROPDOWN[selected_topic_label]
    checklist_path = BOOKS_DIR / target_md_name if target_md_name else None

    subtopics = [it["title"] for it in get_checklist_items(checklist_path)] if checklist_path else ["General / Unmapped"]
    selected_subtopic = st.selectbox("Select Sub-topic", subtopics or ["General / Unmapped"])
    custom_title = st.text_input("Page Title", value=selected_subtopic)

    with st.expander("Readability & Compression Settings"):
        col1, col2 = st.columns(2)
        with col1:
            max_width = st.slider("Max Width (px)", 800, 2200, 1500, 100)
            quality = st.slider("JPEG Quality", 45, 95, 78, 5)
        with col2:
            grayscale = st.checkbox("Grayscale (sharper ink, smaller file)", value=True)
            contrast = st.slider("Contrast Boost", 1.0, 2.0, 1.35, 0.05)
            sharpness = st.slider("Sharpness Boost", 1.0, 2.5, 1.5, 0.1)

    uploaded_file = st.file_uploader("Upload Handwritten Note Image", type=["jpg", "jpeg", "png", "webp"])
    if uploaded_file:
        if st.session_state.get("last_up") != uploaded_file.name:
            with st.spinner("Reading top page number (045800–055000)..."):
                detected = detect_page_number_from_top(uploaded_file)
            st.session_state["last_up"] = uploaded_file.name
            st.session_state["det_page"] = detected or "045800"
            if detected:
                st.success(f"Detected page number: **`{detected}`**")
            else:
                st.warning("Could not auto-detect page number — enter it manually below.")

        page_code_input = st.text_input("Confirm Page Number (045800 – 055000)", value=st.session_state.get("det_page", "045800"), max_chars=6).strip()

        if st.button("Enhance, Save & Update Book", type="primary"):
            if not re.fullmatch(r"\d{6}", page_code_input) or not (MIN_PAGE <= int(page_code_input) <= MAX_PAGE):
                st.error("Page number must be 6 digits between **045800** and **055000**.")
            else:
                topic_dir = NOTES_DIR / folder_name
                images_dir = topic_dir / "images"
                images_dir.mkdir(parents=True, exist_ok=True)
                img_path = images_dir / f"{page_code_input}.jpg"
                page_path = topic_dir / f"{page_code_input}.md"

                enhance_and_compress(uploaded_file, img_path, max_width, quality, grayscale, contrast, sharpness)
                page_path.write_text(
                    f"<!--\ntopic_file: {target_md_name or 'others'}\nmaps_to: {selected_subtopic}\npage_number: {page_code_input}\n-->\n\n# 📓 {custom_title}\n",
                    encoding="utf-8",
                )
                rebuild_all_books()
                if checklist_path:
                    inject_link_into_checklist(checklist_path, selected_subtopic, page_code_input, page_path.relative_to(BOOKS_DIR).as_posix())
                st.success(f"Saved `{img_path.name}` ({img_path.stat().st_size / 1024:.0f} KB) and rebuilt book index!")

# --- TAB 4: BOOK VIEWER & INDEX ---
with tab_book:
    view_topic = st.selectbox("Filter Topic", ["All"] + list(TOPICS_DROPDOWN.keys()), key="view_topic")
    all_pages = []
    for label, (_, folder) in TOPICS_DROPDOWN.items():
        if view_topic != "All" and label != view_topic:
            continue
        tdir = NOTES_DIR / folder
        if not tdir.exists():
            continue
        for p in sorted(tdir.glob("*.md")):
            if re.fullmatch(r"\d{6}\.md", p.name):
                all_pages.append((p.stem, label, p, tdir / "images" / f"{p.stem}.jpg"))

    if not all_pages:
        st.info("No handwritten pages uploaded yet. Use the **Upload Notes** tab to add your first page.")
    else:
        page_options = [f"{code} — {lbl}" for code, lbl, _, _ in sorted(all_pages, key=lambda x: x[0])]
        selected_page_str = st.selectbox("Select Page", page_options)
        sel_code = selected_page_str.split(" — ")[0]
        _, lbl, p_md, p_img = next(x for x in all_pages if x[0] == sel_code)
        st.markdown(f"### Page `{sel_code}` ({lbl})")
        if p_img.exists():
            st.image(str(p_img), use_container_width=True)
        else:
            st.warning(f"Image file `{p_img}` not found.")

# --- TAB 5: SYNC & REBUILD ---
with tab_sync:
    st.subheader("Maintenance & Git Sync")
    col_a, col_b = st.columns(2)
    if col_a.button("Update README.md Dashboard", type="primary"):
        sync_readme_dashboard(df, totals)
        st.success("`README.md` progress dashboard updated!")
    if col_b.button("Rebuild Master Book & Topic Indexes"):
        rebuild_all_books()
        st.success("`BOOK_INDEX.md` and all topic `README.md` indexes rebuilt!")

    st.divider()
    st.subheader("Local Git Status")
    try:
        status_out = subprocess.check_output(["git", "status", "--short"], text=True, stderr=subprocess.STDOUT)
        st.code(status_out or "Working tree clean.", language="text")
    except Exception as e:
        st.warning(f"Could not run git status: {e}")
