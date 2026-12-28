from datetime import datetime, timedelta, timezone
from pathlib import Path
import hashlib
import hmac
import io
import json
import os
import re
import shutil
import subprocess
import cv2
import numpy as np
import pandas as pd
from PIL import Image, ImageEnhance, ImageOps
import streamlit as st

# ---------- CONFIG ----------
BOOKS_DIR = Path("01-career-book")
NOTES_DIR = BOOKS_DIR / "notes"
README_PATH = Path("README.md")
BOOKMARKS_FILE = NOTES_DIR / "bookmarks.json"
TRASH_DIR = NOTES_DIR / ".trash"
TRASH_META_FILE = TRASH_DIR / "trash.json"
TRASH_RETENTION_DAYS = 30
REQUIRED_PWD_LEN = 15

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


# ---------- ADMIN AUTH HELPERS ----------
def verify_admin_password(password: str) -> bool:
    if len(password) != REQUIRED_PWD_LEN:
        return False
    try:
        salt = st.secrets["ADMIN_PWD_SALT"]
        expected_hash = st.secrets["ADMIN_PWD_HASH"]
    except KeyError:
        st.error("Missing `ADMIN_PWD_SALT` or `ADMIN_PWD_HASH` in `.streamlit/secrets.toml`.")
        return False
    except Exception:
        st.error("Could not load `.streamlit/secrets.toml`. Create it with `ADMIN_PWD_SALT` and `ADMIN_PWD_HASH`.")
        return False
    candidate_hash = hashlib.sha256((salt + password).encode("utf-8")).hexdigest()
    return hmac.compare_digest(candidate_hash, expected_hash)


def is_admin_unlocked() -> bool:
    return bool(st.session_state.get("admin_unlocked", False))


def render_admin_sidebar():
    with st.sidebar:
        st.header("🔒 Admin Access")
        if is_admin_unlocked():
            st.success("Editing **Unlocked**")
            if st.button("Lock Editing", use_container_width=True):
                st.session_state["admin_unlocked"] = False
                st.rerun()
        else:
            st.caption("Enter the 15-character password to enable editing features.")
            pwd_input = st.text_input(
                "Admin Password (15 chars)",
                type="password",
                max_chars=REQUIRED_PWD_LEN,
                key="sidebar_admin_pwd",
            )
            if st.button("Unlock Editing", type="primary", use_container_width=True):
                if verify_admin_password(pwd_input):
                    st.session_state["admin_unlocked"] = True
                    st.rerun()
                else:
                    st.error("Invalid password (must be your exact 15-character password).")


# ---------- PROGRESS & CHECKLIST HELPERS ----------
def clean_filename_label(filename: str) -> str:
    """Returns filename without extension, underscores, or surrounding spaces."""
    stem = Path(filename).stem
    return stem.replace("_", "").strip()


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


def scan_progress() -> tuple[pd.DataFrame, dict]:
    rows = []
    totals = {"open": 0, "in_progress": 0, "done": 0}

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


def get_checklist_items(md_path: Path | None) -> list[dict]:
    items = []
    if not md_path or not md_path.exists():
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
    total_notes = int(df["Notes"].sum()) if not df.empty and "Notes" in df.columns else 0
    folder_map = {f: folder for f, _, _, folder in TOPIC_ORDER}

    for _, r in df.iterrows():
        pct = int(r["Progress %"])
        notes_count = int(r.get("Notes", 0))
        folder = folder_map.get(r["File"])
        if notes_count > 0 and folder:
            note_dir = NOTES_DIR / folder
            note_pages = sorted(p for p in note_dir.glob("*.md") if re.fullmatch(r"\d{6}\.md", p.name))
            if note_pages:
                notes_cell = f"[📖 {notes_count}]({note_pages[0].as_posix()})"
            else:
                notes_cell = str(notes_count)
        else:
            notes_cell = "0"

        rows.append(
            f"| {r['#']} | [{r['Topic']}]({BOOKS_DIR.name}/{r['File']}) | {r['Total']} | "
            f"{r['Open']} | {r['In Progress']} | {r['Done']} | {notes_cell} | "
            f"`{make_progress_bar(pct)}` {pct}% |"
        )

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

    readme = README_PATH.read_text(encoding="utf-8") if README_PATH.exists() else "# Career-Buddy\n"
    pattern = re.compile(rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}", re.DOTALL)
    replacement = f"{START_MARKER}\n\n{book_banner}\n{table}\n\n{END_MARKER}"
    updated = (
        pattern.sub(replacement, readme)
        if pattern.search(readme)
        else f"{readme.rstrip()}\n\n## Progress Dashboard\n\n{replacement}\n"
    )
    README_PATH.write_text(updated, encoding="utf-8")


# ---------- BOOK METADATA, COLLECTION & TRASH ----------
def load_book_meta() -> dict:
    if BOOKMARKS_FILE.exists():
        try:
            return json.loads(BOOKMARKS_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"bookmarks": [], "notes": {}}


def save_book_meta(data: dict):
    NOTES_DIR.mkdir(parents=True, exist_ok=True)
    BOOKMARKS_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


def load_trash_meta() -> dict:
    if TRASH_META_FILE.exists():
        try:
            return json.loads(TRASH_META_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}


def save_trash_meta(data: dict):
    TRASH_DIR.mkdir(parents=True, exist_ok=True)
    TRASH_META_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


def collect_all_book_pages() -> list[dict]:
    pages = []
    for label, (_, folder) in TOPICS_DROPDOWN.items():
        tdir = NOTES_DIR / folder
        if not tdir.exists():
            continue
        for p in sorted(tdir.glob("*.md")):
            if not re.fullmatch(r"\d{6}\.md", p.name):
                continue
            text = p.read_text(encoding="utf-8")
            t_match = re.search(r"^#\s*📓\s*(.+)$", text, re.MULTILINE)
            s_match = re.search(r"maps_to:\s*(.+)", text)
            pages.append({
                "code": p.stem,
                "topic": label,
                "folder": folder,
                "title": t_match.group(1).strip() if t_match else f"Page {p.stem}",
                "subtopic": s_match.group(1).strip() if s_match else "General",
                "md_path": p,
                "img_path": tdir / "images" / f"{p.stem}.jpg",
            })
    return sorted(pages, key=lambda x: x["code"])


def find_existing_page(page_code: str) -> dict | None:
    for p in collect_all_book_pages():
        if p["code"] == page_code:
            return p
    trash_entry = load_trash_meta().get(page_code)
    if trash_entry:
        return {**trash_entry, "in_trash": True}
    return None


def remove_page_links_from_checklists(page_code: str):
    link_re = re.compile(rf"\s*\(\[📝\s*{re.escape(page_code)}\]\([^)]+\)\)")
    for filename, _, _, _ in TOPIC_ORDER:
        md_file = BOOKS_DIR / filename
        if not md_file.exists():
            continue
        text = md_file.read_text(encoding="utf-8")
        new_text = link_re.sub("", text)
        if new_text != text:
            md_file.write_text(new_text, encoding="utf-8")


def soft_delete_book_page(p_info: dict):
    TRASH_DIR.mkdir(parents=True, exist_ok=True)
    code = p_info["code"]

    trashed_md = TRASH_DIR / f"{code}.md"
    trashed_img = TRASH_DIR / f"{code}.jpg"

    if p_info["md_path"].exists():
        shutil.move(str(p_info["md_path"]), str(trashed_md))
    if p_info["img_path"].exists():
        shutil.move(str(p_info["img_path"]), str(trashed_img))

    remove_page_links_from_checklists(code)

    meta = load_book_meta()
    was_bookmarked = code in meta.get("bookmarks", [])
    saved_note = meta.get("notes", {}).pop(code, "")
    meta["bookmarks"] = [b for b in meta.get("bookmarks", []) if b != code]
    save_book_meta(meta)

    trash = load_trash_meta()
    trash[code] = {
        "code": code,
        "topic": p_info["topic"],
        "folder": p_info["folder"],
        "subtopic": p_info["subtopic"],
        "title": p_info["title"],
        "was_bookmarked": was_bookmarked,
        "saved_note": saved_note,
        "deleted_at": datetime.now(timezone.utc).isoformat(),
    }
    save_trash_meta(trash)
    rebuild_all_books()


def recover_book_page(page_code: str) -> bool:
    trash = load_trash_meta()
    entry = trash.get(page_code)
    if not entry:
        return False

    topic_label = entry["topic"]
    target_md_name, folder_name = TOPICS_DROPDOWN.get(topic_label, (None, "others"))
    topic_dir = NOTES_DIR / folder_name
    images_dir = topic_dir / "images"
    topic_dir.mkdir(parents=True, exist_ok=True)
    images_dir.mkdir(parents=True, exist_ok=True)

    trashed_md = TRASH_DIR / f"{page_code}.md"
    trashed_img = TRASH_DIR / f"{page_code}.jpg"
    dest_md = topic_dir / f"{page_code}.md"
    dest_img = images_dir / f"{page_code}.jpg"

    if trashed_md.exists():
        shutil.move(str(trashed_md), str(dest_md))
    if trashed_img.exists():
        shutil.move(str(trashed_img), str(dest_img))

    meta = load_book_meta()
    if entry.get("was_bookmarked") and page_code not in meta.get("bookmarks", []):
        meta.setdefault("bookmarks", []).append(page_code)
        meta["bookmarks"] = sorted(meta["bookmarks"])
    if entry.get("saved_note"):
        meta.setdefault("notes", {})[page_code] = entry["saved_note"]
    save_book_meta(meta)

    if target_md_name and dest_md.exists():
        inject_link_into_checklist(
            BOOKS_DIR / target_md_name,
            entry["subtopic"],
            page_code,
            dest_md.relative_to(BOOKS_DIR).as_posix(),
        )

    trash.pop(page_code, None)
    save_trash_meta(trash)
    rebuild_all_books()
    return True


def permanently_delete_from_trash(page_code: str):
    for ext in (".md", ".jpg"):
        f = TRASH_DIR / f"{page_code}{ext}"
        if f.exists():
            f.unlink()
    trash = load_trash_meta()
    trash.pop(page_code, None)
    save_trash_meta(trash)


def purge_expired_trash() -> int:
    trash = load_trash_meta()
    now = datetime.now(timezone.utc)
    expired = []
    for code, entry in trash.items():
        try:
            deleted_dt = datetime.fromisoformat(entry["deleted_at"])
            if now - deleted_dt >= timedelta(days=TRASH_RETENTION_DAYS):
                expired.append(code)
        except Exception:
            continue
    for code in expired:
        permanently_delete_from_trash(code)
    return len(expired)


def empty_all_trash() -> int:
    """Permanently deletes every page currently in .trash/ and clears trash.json."""
    trash = load_trash_meta()
    codes = list(trash.keys())
    for code in codes:
        permanently_delete_from_trash(code)
    return len(codes)


def days_remaining_in_trash(deleted_at_iso: str) -> int:
    try:
        deleted_dt = datetime.fromisoformat(deleted_at_iso)
        elapsed = (datetime.now(timezone.utc) - deleted_dt).days
        return max(0, TRASH_RETENTION_DAYS - elapsed)
    except Exception:
        return TRASH_RETENTION_DAYS


def update_page_chapter_and_subtopic(
    p_info: dict,
    new_topic_label: str,
    new_subtopic: str,
    new_title: str,
):
    new_md_name, new_folder = TOPICS_DROPDOWN[new_topic_label]
    new_topic_dir = NOTES_DIR / new_folder
    new_images_dir = new_topic_dir / "images"
    new_topic_dir.mkdir(parents=True, exist_ok=True)
    new_images_dir.mkdir(parents=True, exist_ok=True)

    new_md_path = new_topic_dir / f"{p_info['code']}.md"
    new_img_path = new_images_dir / f"{p_info['code']}.jpg"

    remove_page_links_from_checklists(p_info["code"])

    if p_info["img_path"].resolve() != new_img_path.resolve() and p_info["img_path"].exists():
        shutil.move(str(p_info["img_path"]), str(new_img_path))
    if p_info["md_path"].resolve() != new_md_path.resolve() and p_info["md_path"].exists():
        p_info["md_path"].unlink()

    new_md_path.write_text(
        f"<!--\ntopic_file: {new_md_name or 'others'}\nmaps_to: {new_subtopic}\npage_number: {p_info['code']}\n-->\n\n"
        f"# 📓 {new_title}\n",
        encoding="utf-8",
    )
    rebuild_all_books()

    if new_md_name:
        checklist_path = BOOKS_DIR / new_md_name
        inject_link_into_checklist(
            checklist_path,
            new_subtopic,
            p_info["code"],
            new_md_path.relative_to(BOOKS_DIR).as_posix(),
        )


# ---------- CUSTOM SCAN AREA, PAGE NUMBER & SUB-TOPIC DETECTION ----------
def make_3_views_from_crop(orig_crop: Image.Image) -> tuple[Image.Image, Image.Image, Image.Image]:
    enh_crop = ImageOps.grayscale(orig_crop)
    enh_crop = ImageOps.autocontrast(enh_crop, cutoff=2)
    enh_crop = ImageEnhance.Contrast(enh_crop).enhance(1.65)
    enh_crop = ImageEnhance.Sharpness(enh_crop).enhance(1.9)

    gray_arr = cv2.cvtColor(np.array(orig_crop), cv2.COLOR_RGB2GRAY)
    gray_arr = cv2.GaussianBlur(gray_arr, (3, 3), 0)
    bw_arr = cv2.adaptiveThreshold(
        gray_arr, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 25, 11
    )
    bw_crop = Image.fromarray(bw_arr)
    return orig_crop, enh_crop, bw_crop


def draw_crop_overlay(img: Image.Image, box: tuple[int, int, int, int]) -> Image.Image:
    arr = np.array(img.convert("RGB")).copy()
    x1, y1, x2, y2 = box
    thickness = max(4, min(img.width, img.height) // 250)
    cv2.rectangle(arr, (x1, y1), (x2, y2), (255, 45, 45), thickness)
    return Image.fromarray(arr)


def _normalize_ocr_digits(text: str) -> str:
    table = str.maketrans({"O": "0", "o": "0", "I": "1", "l": "1", "|": "1", "S": "5", "s": "5", "B": "8"})
    return re.sub(r"[,\s\-.:]", "", text.translate(table))


def _extract_valid_page_code(text: str) -> str | None:
    for candidate_text in (re.sub(r"[,\s\-]", "", text), _normalize_ocr_digits(text)):
        m = re.search(r"0?(45[89]\d{2}|4[6-9]\d{3}|5[0-4]\d{3}|55000)", candidate_text)
        if m:
            num = int(m.group(0))
            if MIN_PAGE <= num <= MAX_PAGE:
                return f"{num:06d}"
    return None


def _run_gemini_header_pass(orig_crop: Image.Image, enh_crop: Image.Image, bw_crop: Image.Image, api_key: str) -> dict:
    from google import genai
    from google.genai import types

    bufs = []
    for im in (orig_crop, enh_crop, bw_crop):
        b = io.BytesIO()
        im.save(b, format="JPEG", quality=92)
        bufs.append(b.getvalue())

    client = genai.Client(api_key=api_key)
    prompt = (
        "You are reading the selected region of a handwritten or printed notebook page. "
        "Extract the page number strictly inside the range 045800 to 055000. "
        "It may be printed or handwritten, prefixed with 'P', 'Pg', 'No.', 'Page', or have leading zeros omitted (e.g. 45812).\n"
        "Three versions of the exact same crop are attached: (1) original color, (2) high-contrast grayscale, and (3) cleaned B&W.\n"
        "Return ONLY valid JSON:\n"
        '{"page_number": "045812" or null, "raw_text": "exact text seen", "confidence": "high" | "medium" | "low"}'
    )
    resp = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            types.Part.from_bytes(data=bufs[0], mime_type="image/jpeg"),
            types.Part.from_bytes(data=bufs[1], mime_type="image/jpeg"),
            types.Part.from_bytes(data=bufs[2], mime_type="image/jpeg"),
            prompt,
        ],
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )
    return json.loads(resp.text.strip())


def detect_page_number_from_box(image_file, box_pct: tuple[int, int, int, int]) -> dict:
    image_file.seek(0)
    raw_img = Image.open(image_file)
    base_img = ImageOps.exif_transpose(raw_img.convert("RGB"))
    image_file.seek(0)

    w, h = base_img.size
    lp, tp, rp, bp = box_pct
    x1 = max(0, int(w * lp / 100))
    y1 = max(0, int(h * tp / 100))
    x2 = min(w, int(w * rp / 100))
    y2 = min(h, int(h * bp / 100))

    if x2 <= x1 or y2 <= y1:
        x1, y1, x2, y2 = 0, 0, w, max(80, int(h * 0.15))

    orig_crop = base_img.crop((x1, y1, x2, y2))
    orig_crop, enh_crop, bw_crop = make_3_views_from_crop(orig_crop)

    result = {
        "page": None,
        "confidence": "none",
        "method": "none",
        "raw_text": "",
        "preview": bw_crop,
        "overlay": draw_crop_overlay(base_img, (x1, y1, x2, y2)),
    }

    api_key = os.getenv("GEMINI_API_KEY")
    if api_key:
        try:
            data = _run_gemini_header_pass(orig_crop, enh_crop, bw_crop, api_key)
            raw = str(data.get("raw_text") or "")
            cand = str(data.get("page_number") or "")
            valid = _extract_valid_page_code(cand) or _extract_valid_page_code(raw)
            if valid:
                result.update({
                    "page": valid,
                    "confidence": data.get("confidence", "medium"),
                    "method": "Gemini Vision (custom box)",
                    "raw_text": raw,
                })
                return result
            result["raw_text"] = raw
        except Exception as e:
            result["raw_text"] = f"Gemini error: {e}"

    try:
        import pytesseract  # type: ignore[import-not-found]

        for cfg in (
            "--psm 6 -c tessedit_char_whitelist=0123456789",
            "--psm 11 -c tessedit_char_whitelist=0123456789",
        ):
            ocr_text = pytesseract.image_to_string(bw_crop, config=cfg)
            valid = _extract_valid_page_code(ocr_text)
            if valid:
                result.update({
                    "page": valid,
                    "confidence": "low",
                    "method": "Tesseract OCR (custom box)",
                    "raw_text": ocr_text.strip(),
                })
                return result
    except Exception:
        pass

    return result


def suggest_subtopic_from_image(
    image_file,
    topic_label: str,
    available_subtopics: list[str],
) -> dict:
    """Scans the full page image and suggests the closest sub-topic and a short title."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or not available_subtopics:
        return {"subtopic": None, "title": None, "reason": "GEMINI_API_KEY missing or no sub-topics."}

    image_file.seek(0)
    raw_img = ImageOps.exif_transpose(Image.open(image_file).convert("RGB"))
    image_file.seek(0)

    if raw_img.width > 1200:
        ratio = 1200 / raw_img.width
        raw_img = raw_img.resize((1200, int(raw_img.height * ratio)), Image.Resampling.LANCZOS)

    buf = io.BytesIO()
    raw_img.save(buf, format="JPEG", quality=85)

    from google import genai
    from google.genai import types

    client = genai.Client(api_key=api_key)
    subtopic_bullets = "\n".join(f"- {s}" for s in available_subtopics)
    prompt = (
        f"You are analyzing a handwritten study note page for the chapter '{topic_label}'.\n"
        f"Choose the single best matching sub-topic EXACTLY from this list:\n{subtopic_bullets}\n\n"
        "Also generate a short 3–6 word page title summarizing the main content on the page.\n"
        "Return ONLY valid JSON:\n"
        '{"subtopic": "<exact match from list>", "title": "<short title>", "confidence": "high" | "medium" | "low"}'
    )
    try:
        resp = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                types.Part.from_bytes(data=buf.getvalue(), mime_type="image/jpeg"),
                prompt,
            ],
            config=types.GenerateContentConfig(response_mime_type="application/json"),
        )
        data = json.loads(resp.text.strip())
        suggested = data.get("subtopic")
        if suggested not in available_subtopics:
            suggested = available_subtopics[0]
        return {
            "subtopic": suggested,
            "title": (data.get("title") or "").strip(),
            "confidence": data.get("confidence", "medium"),
        }
    except Exception as e:
        return {"subtopic": None, "title": None, "reason": str(e)}


# ---------- RESIZE, CLEANING & MIN-SIZE OPTIMIZATION ----------
def _save_min_size_high_quality(out_img: Image.Image, out_path: Path, quality: int, target_kb: int = 180):
    """Saves image at minimum file size while preserving sharp handwriting quality."""
    out_img = out_img.convert("RGB") if out_img.mode not in ("RGB", "L") else out_img
    min_q = 65

    q = quality
    best_bytes = None
    while q >= min_q:
        buf = io.BytesIO()
        out_img.save(
            buf,
            format="JPEG",
            optimize=True,
            progressive=True,
            quality=q,
            subsampling=0 if q >= 78 else 1,
        )
        data = buf.getvalue()
        best_bytes = data
        if len(data) / 1024 <= target_kb:
            break
        q -= 5

    out_path.write_bytes(best_bytes)


def enhance_and_compress(
    uploaded_file,
    out_path: Path,
    max_width: int = 1600,
    quality: int = 82,
    clean_mode: str = "Original Quality (No Editing)",
    denoise_strength: int = 8,
    contrast: float = 1.35,
    sharpness: float = 1.5,
    target_kb: int = 180,
):
    uploaded_file.seek(0)
    pil_img = ImageOps.exif_transpose(Image.open(uploaded_file).convert("RGB"))

    if pil_img.width > max_width:
        ratio = max_width / pil_img.width
        pil_img = pil_img.resize((max_width, int(pil_img.height * ratio)), Image.Resampling.LANCZOS)

    if clean_mode == "Original Quality (No Editing)":
        _save_min_size_high_quality(pil_img, out_path, quality=quality, target_kb=target_kb)
        return

    arr = np.array(pil_img)

    if clean_mode == "B&W Crisp Scan (Best for Ink)":
        gray = cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY)
        if denoise_strength > 0:
            gray = cv2.fastNlMeansDenoising(gray, h=denoise_strength, templateWindowSize=7, searchWindowSize=21)
        cleaned = cv2.adaptiveThreshold(
            gray,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            25,
            12,
        )
        out_img = Image.fromarray(cleaned)

    elif clean_mode == "White Background (Keep Pen Colors)":
        result_planes = []
        for plane in cv2.split(arr):
            dilated = cv2.dilate(plane, np.ones((7, 7), np.uint8))
            bg = cv2.medianBlur(dilated, 21)
            diff = 255 - cv2.absdiff(plane, bg)
            norm = cv2.normalize(diff, None, alpha=0, beta=255, norm_type=cv2.NORM_MINMAX, dtype=cv2.CV_8UC1)
            result_planes.append(norm)
        cleaned = cv2.merge(result_planes)
        out_img = Image.fromarray(cleaned)
        out_img = ImageEnhance.Contrast(out_img).enhance(contrast)
        out_img = ImageEnhance.Sharpness(out_img).enhance(sharpness)

    else:
        out_img = ImageOps.grayscale(pil_img)
        out_img = ImageOps.autocontrast(out_img, cutoff=2)
        out_img = ImageEnhance.Contrast(out_img).enhance(contrast)
        out_img = ImageEnhance.Sharpness(out_img).enhance(sharpness)

    _save_min_size_high_quality(out_img, out_path, quality=quality, target_kb=target_kb)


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

    all_pages_sorted = collect_all_book_pages()
    first_code = all_pages_sorted[0]["code"] if all_pages_sorted else "045800"
    first_rel = (
        f"../{all_pages_sorted[0]['folder']}/{first_code}.md"
        if all_pages_sorted
        else "../BOOK_INDEX.md"
    )

    pages = sorted(p for p in topic_dir.glob("*.md") if re.fullmatch(r"\d{6}\.md", p.name))
    sibling_pages_js = json.dumps([
        {"num": idx_p, "code": p_item.stem, "img": f"images/{p_item.stem}.jpg", "href": p_item.name}
        for idx_p, p_item in enumerate(pages, start=1)
    ])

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

        top_home_bar = (
            f"[🏠 README.md](../../../README.md) &nbsp;|&nbsp; "
            f"**📚 Read Handwritten Notes Book:** "
            f"[📖 Open Master Book Index](../BOOK_INDEX.md) &nbsp;|&nbsp; "
            f"[▶ Start Reading (Page {first_code})]({first_rel})"
        )
        nav_bar = (
            f"{prev_link}[🏠 Topic Index](README.md) | "
            f"[📚 Master Book](../BOOK_INDEX.md){checklist_link}{next_link}"
        )

        # Running page numbers (1 to N) across the topic with current page bolded
        running_nums = []
        for idx_p, p_item in enumerate(pages, start=1):
            if p_item.stem == page_code:
                running_nums.append(f"**[{idx_p}]**")
            else:
                running_nums.append(f"[{idx_p}]({p_item.name})")
        topic_end_link = f"[📂 {topic_label}](README.md)"
        if target_md_name:
            topic_end_link += f" · [✅ Checklist](../../{target_md_name})"
        running_pages_bar = (
            f"**Pages:** {' · '.join(running_nums)} &nbsp;|&nbsp; {topic_end_link}"
        )

        meta_bar = f"> **Topic:** {topic_label} &nbsp;|&nbsp; **Sub-topic:** {subtopic} &nbsp;|&nbsp; **Page:** `{page_code}`"

        multi_page_viewer_html = f"""
<style>
  .cb-toolbar {{
    display: flex; flex-wrap: wrap; align-items: center; gap: 8px;
    background: #0f172a; color: #f8fafc; padding: 10px 14px;
    border-radius: 10px; border-left: 5px solid #f59e0b; margin: 12px 0;
  }}
  .cb-toolbar button {{
    background: #1e293b; color: #f8fafc; border: 1px solid #334155;
    padding: 5px 12px; border-radius: 6px; cursor: pointer; font-weight: 600;
  }}
  .cb-toolbar button.active {{
    background: #f59e0b; color: #0f172a; border-color: #f59e0b;
  }}
  .cb-toolbar button:hover:not(.active) {{ background: #334155; }}
  .cb-grid {{
    display: grid; gap: 14px; margin: 14px 0;
    grid-template-columns: repeat(1, 1fr);
  }}
  .cb-card {{
    background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px;
    padding: 8px; text-align: center;
  }}
  .cb-card img {{ width: 100%; height: auto; border-radius: 4px; display: block; }}
  .cb-card a {{
    display: inline-block; margin-top: 6px; font-size: 0.85rem;
    font-weight: 600; color: #0f172a; text-decoration: none;
  }}
</style>

<div class="cb-toolbar">
  <span><strong>📖 View Mode:</strong></span>
  <button onclick="cbSetCols(1)" id="cb-btn-1" class="active">1 Page</button>
  <button onclick="cbSetCols(2)" id="cb-btn-2">2 Pages</button>
  <button onclick="cbSetCols(3)" id="cb-btn-3">3 Pages</button>
  <button onclick="cbSetCols(4)" id="cb-btn-4">4 Pages</button>
  <span style="margin-left:auto; font-size:0.85rem; color:#cbd5e1;" id="cb-status">Showing page {i + 1} of {len(pages)}</span>
</div>

<div id="cb-page-grid" class="cb-grid">
  <div class="cb-card">
    <img src="images/{page_code}.jpg" alt="Page {page_code}" />
    <a href="{page_code}.html">Page {i + 1} (<code>{page_code}</code>)</a>
  </div>
</div>

<script>
  const CB_PAGES = {sibling_pages_js};
  const CB_START_IDX = {i};

  function cbSetCols(n) {{
    const grid = document.getElementById("cb-page-grid");
    const status = document.getElementById("cb-status");
    grid.style.gridTemplateColumns = `repeat(${{n}}, 1fr)`;
    [1, 2, 3, 4].forEach(k => {{
      const btn = document.getElementById(`cb-btn-${{k}}`);
      if (btn) btn.classList.toggle("active", k === n);
    }});

    const slice = CB_PAGES.slice(CB_START_IDX, CB_START_IDX + n);
    grid.innerHTML = slice.map(p => `
      <div class="cb-card">
        <a href="${{p.href.replace('.md', '.html')}}" style="margin:0;">
          <img src="${{p.img}}" alt="Page ${{p.code}}" />
        </a>
        <a href="${{p.href.replace('.md', '.html')}}">Page ${{p.num}} (<code>${{p.code}}</code>)</a>
      </div>
    `).join("");

    status.textContent = slice.length > 1
      ? `Showing pages ${{slice[0].num}}–${{slice[slice.length - 1].num}} of ${{CB_PAGES.length}}`
      : `Showing page ${{slice[0].num}} of ${{CB_PAGES.length}}`;
    localStorage.setItem("cb_read_cols", String(n));
  }}

  const savedCols = parseInt(localStorage.getItem("cb_read_cols") || "1", 10);
  if ([2, 3, 4].includes(savedCols)) cbSetCols(savedCols);
</script>
"""

        page_path.write_text(
            f"<!--\ntopic_file: {target_md_name or 'others'}\nmaps_to: {subtopic}\npage_number: {page_code}\n-->\n\n"
            f"{top_home_bar}\n\n"
            f"# 📓 {title}\n\n"
            f"{meta_bar}\n\n"
            f"{nav_bar}\n\n---\n\n"
            f"{multi_page_viewer_html}\n\n---\n\n"
            f"{nav_bar}\n\n"
            f"{running_pages_bar}\n",
            encoding="utf-8",
        )
        index_rows.append(f"| [{page_code}]({page_code}.md) | {subtopic} | {title} |")

    readme_lines = [
        f"[🏠 README.md](../../../README.md) &nbsp;|&nbsp; "
        f"**📚 Read Handwritten Notes Book:** "
        f"[📖 Open Master Book Index](../BOOK_INDEX.md) &nbsp;|&nbsp; "
        f"[▶ Start Reading (Page {first_code})]({first_rel})",
        "",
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
        "[🏠 README.md](../../README.md) &nbsp;|&nbsp; **📚 Read Handwritten Notes Book**",
        "",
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
        sections.extend([
            "",
            "## All Pages (Sorted by Page Number)",
            "",
            "| Page # | Topic | Link |",
            "| :---: | :--- | :--- |",
        ])
        for code, label, rel_path in sorted(all_pages_rows, key=lambda x: x[0]):
            sections.append(f"| `{code}` | {label} | [View Page]({rel_path}) |")
    (NOTES_DIR / "BOOK_INDEX.md").write_text("\n".join(sections) + "\n", encoding="utf-8")

    # Always keep README.md Book banner & live page count in sync
    if README_PATH.exists():
        df_cur, totals_cur = scan_progress()
        sync_readme_dashboard(df_cur, totals_cur)


# ---------- UI ----------
st.set_page_config(page_title="Career-Buddy Hub", page_icon="📚", layout="wide")
st.title("📚 Career-Buddy Control Center")
render_admin_sidebar()
unlocked = is_admin_unlocked()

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

# --- TAB 1: PROGRESS DASHBOARD (Read-Only + Quick Book Reading Links) ---
with tab_dash:
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Total Items", grand_total)
    c2.metric("🟡 Open", totals["open"])
    c3.metric("🔵 In Progress", totals["in_progress"])
    c4.metric("🟢 Done", totals["done"])
    c5.metric("Completion", f"{overall_pct}%")

    if not df.empty:
        all_pages_dash = collect_all_book_pages()
        st.dataframe(df.drop(columns=["File"]), use_container_width=True, hide_index=True)

        topics_with_notes = df[df["Notes"] > 0]
        if not topics_with_notes.empty:
            st.caption("📖 **Jump directly to Book Reading Mode:**")
            btn_cols = st.columns(min(len(topics_with_notes), 5))
            for i, (_, r) in enumerate(topics_with_notes.iterrows()):
                folder = next(fld for f, _, _, fld in TOPIC_ORDER if f == r["File"])
                first_idx = next(
                    (idx for idx, p in enumerate(all_pages_dash) if p["folder"] == folder),
                    None,
                )
                if first_idx is not None:
                    with btn_cols[i % len(btn_cols)]:
                        if st.button(f"📖 {r['Topic']} ({r['Notes']})", key=f"dash_read_{folder}", use_container_width=True):
                            st.session_state["book_idx"] = first_idx
                            st.session_state["book_section"] = "📖 Read Book"
                            st.info(
                                f"Loaded **{r['Topic']}** (Page `{all_pages_dash[first_idx]['code']}`). "
                                "Click the **📖 Book Viewer & Index** tab above to read."
                            )

        st.subheader("Status Breakdown by Topic")
        chart_df = df.set_index("Topic")[["Open", "In Progress", "Done"]]
        st.bar_chart(chart_df)
    else:
        st.info("No checklist files found inside `01-career-book/`.")

# --- TAB 2: CHECKLIST EDITOR (Edit Guarded) ---
with tab_check:
    topic_choice = st.selectbox("Choose Topic", [f"{n}. {t}" for _, n, t, _ in TOPIC_ORDER], key="chk_topic")
    selected_num = int(topic_choice.split(".")[0])
    filename = next(f for f, n, _, _ in TOPIC_ORDER if n == selected_num)
    md_path = BOOKS_DIR / filename

    status_filter = st.multiselect("Filter by Status", STATUS_OPTIONS, default=STATUS_OPTIONS)
    items = [it for it in get_checklist_items(md_path) if it["status"] in status_filter]

    if not unlocked:
        st.info("🔒 Read-only mode. Enter the 15-character admin password in the sidebar to edit checklist statuses.")

    st.caption(f"Viewing `{md_path}` — showing {len(items)} item(s)")
    for it in items:
        if unlocked:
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
        else:
            st.markdown(it["raw"])

# --- TAB 3: UPLOAD NOTES (Edit Guarded) ---
with tab_upload:
    if not unlocked:
        st.warning("🔒 Read-only mode. Enter the 15-character admin password in the sidebar to upload or scan notes.")
    else:
        selected_topic_label = st.selectbox("Select Topic", list(TOPICS_DROPDOWN.keys()), index=0, key="up_topic")
        target_md_name, folder_name = TOPICS_DROPDOWN[selected_topic_label]
        checklist_path = BOOKS_DIR / target_md_name if target_md_name else None

        subtopics = [it["title"] for it in get_checklist_items(checklist_path)] if checklist_path else ["General / Unmapped"]
        selected_subtopic = st.selectbox("Default Sub-topic (auto-updated after scan if Gemini key is set)", subtopics or ["General / Unmapped"])
        custom_title = st.text_input("Default Page Title (used when page number is detected)", value=selected_subtopic)

        with st.expander("Readability, Resize & Size Optimization Settings", expanded=True):
            clean_mode = st.selectbox(
                "Cleaning Mode",
                [
                    "Original Quality (No Editing)",
                    "B&W Crisp Scan (Best for Ink)",
                    "White Background (Keep Pen Colors)",
                    "Grayscale Enhance",
                ],
                index=0,
            )
            r1, r2, r3 = st.columns(3)
            max_width = r1.slider("Max Width (px) — Applies to All Modes", 800, 2200, 1600, 100)
            quality = r2.slider("Starting JPEG Quality", 65, 95, 82, 1)
            target_kb = r3.slider("Target Max Size (KB)", 80, 500, 180, 10)

            if clean_mode == "Original Quality (No Editing)":
                st.caption("Keeps original colors/lighting with **zero filters**, while resizing and optimizing for minimum file size.")
                denoise_strength, contrast, sharpness = 0, 1.0, 1.0
            else:
                col1, col2, col3 = st.columns(3)
                denoise_strength = col1.slider("Paper Grain Removal (Denoise)", 0, 20, 8, 1)
                contrast = col2.slider("Contrast Boost", 1.0, 2.0, 1.45, 0.05)
                sharpness = col3.slider("Sharpness Boost", 1.0, 2.5, 1.6, 0.1)

        st.subheader("Select Scan Area for Page Number")
        preset = st.radio(
            "Quick Region Preset",
            ["Top Strip (~3 cm)", "Top Right Corner", "Top Left Corner", "Custom Box"],
            horizontal=True,
        )

        if preset == "Top Strip (~3 cm)":
            default_x, default_y = (0, 100), (0, 12)
        elif preset == "Top Right Corner":
            default_x, default_y = (60, 100), (0, 18)
        elif preset == "Top Left Corner":
            default_x, default_y = (0, 40), (0, 18)
        else:
            default_x, default_y = (0, 100), (0, 15)

        sc1, sc2 = st.columns(2)
        x_range = sc1.slider("Horizontal Range (%)", 0, 100, default_x, 1)
        y_range = sc2.slider("Vertical Range (%)", 0, 100, default_y, 1)
        box_pct = (x_range[0], y_range[0], x_range[1], y_range[1])

        uploaded_files = st.file_uploader(
            "Upload Handwritten Note Image(s) — Select 1 or Multiple for Bulk Upload",
            type=["jpg", "jpeg", "png", "webp"],
            accept_multiple_files=True,
        )

        if uploaded_files:
            # -------- SINGLE FILE MODE --------
            if len(uploaded_files) == 1:
                uploaded_file = uploaded_files[0]
                fallback_name = clean_filename_label(uploaded_file.name)
                cache_key = f"{uploaded_file.name}_{box_pct}_{selected_topic_label}"
                scan_clicked = st.button("🔍 Scan Selected Area & Suggest Sub-topic")

                if st.session_state.get("last_up_key") != cache_key or scan_clicked:
                    with st.spinner("Scanning page number & suggesting sub-topic..."):
                        det = detect_page_number_from_box(uploaded_file, box_pct=box_pct)
                        sub_sug = suggest_subtopic_from_image(
                            uploaded_file, selected_topic_label, subtopics
                        )
                    st.session_state["last_up_key"] = cache_key
                    st.session_state["det_info"] = det
                    st.session_state["det_page"] = det["page"] or fallback_name
                    st.session_state["sub_sug"] = sub_sug

                det = st.session_state.get("det_info", {})
                sub_sug = st.session_state.get("sub_sug", {})

                pv1, pv2 = st.columns([1, 1])
                if det.get("overlay") is not None:
                    pv1.caption("Selected Region (Red Box)")
                    pv1.image(det["overlay"], use_container_width=True)
                if det.get("preview") is not None:
                    pv2.caption("Cleaned Crop Sent to Reader")
                    pv2.image(det["preview"], use_container_width=True)

                if det.get("page"):
                    st.success(
                        f"Detected **`{det['page']}`** via **{det['method']}** "
                        f"(confidence: `{det['confidence']}`, raw text: `{det['raw_text']}`)"
                    )
                    default_page_val = det["page"]
                    default_title_val = custom_title
                else:
                    st.warning(
                        f"Page number could not be read from image. Showing cleaned filename: **`{fallback_name}`**. "
                        "Please enter the 6-digit page number (`045800–055000`) below."
                    )
                    default_page_val = fallback_name
                    default_title_val = fallback_name

                if sub_sug.get("subtopic"):
                    st.info(
                        f"Suggested Sub-topic: **`{sub_sug['subtopic']}`** "
                        f"(confidence: `{sub_sug.get('confidence', 'medium')}`)"
                    )
                    sug_idx = subtopics.index(sub_sug["subtopic"]) if sub_sug["subtopic"] in subtopics else 0
                    final_subtopic = st.selectbox(
                        "Confirm Sub-topic",
                        subtopics,
                        index=sug_idx,
                        key="confirm_sub_single",
                    )
                    if sub_sug.get("title"):
                        default_title_val = sub_sug["title"]
                else:
                    final_subtopic = selected_subtopic

                page_code_input = st.text_input(
                    "Confirm Page Number (045800 – 055000)",
                    value=st.session_state.get("det_page", default_page_val),
                ).strip()
                final_title_input = st.text_input("Page Title to Save", value=default_title_val).strip() or custom_title

                if st.button("Save & Update Book", type="primary"):
                    if not re.fullmatch(r"\d{6}", page_code_input) or not (MIN_PAGE <= int(page_code_input) <= MAX_PAGE):
                        st.error("Page number must be 6 digits between **045800** and **055000**.")
                    else:
                        existing = find_existing_page(page_code_input)
                        if existing:
                            if existing.get("in_trash"):
                                st.error(
                                    f"Page **`{page_code_input}`** is currently in **Trash / Recycle Bin**. "
                                    "Recover or permanently delete it from **Book Viewer & Index → Trash** first."
                                )
                            else:
                                st.error(
                                    f"Duplicate page number blocked: **`{page_code_input}`** already exists "
                                    f"under **{existing['topic']}** (`{existing['subtopic']}`)."
                                )
                        else:
                            topic_dir = NOTES_DIR / folder_name
                            images_dir = topic_dir / "images"
                            images_dir.mkdir(parents=True, exist_ok=True)
                            img_path = images_dir / f"{page_code_input}.jpg"
                            page_path = topic_dir / f"{page_code_input}.md"

                            enhance_and_compress(
                                uploaded_file,
                                img_path,
                                max_width=max_width,
                                quality=quality,
                                clean_mode=clean_mode,
                                denoise_strength=denoise_strength,
                                contrast=contrast,
                                sharpness=sharpness,
                                target_kb=target_kb,
                            )
                            page_path.write_text(
                                f"<!--\ntopic_file: {target_md_name or 'others'}\nmaps_to: {final_subtopic}\npage_number: {page_code_input}\n-->\n\n# 📓 {final_title_input}\n",
                                encoding="utf-8",
                            )
                            if checklist_path:
                                inject_link_into_checklist(
                                    checklist_path,
                                    final_subtopic,
                                    page_code_input,
                                    page_path.relative_to(BOOKS_DIR).as_posix(),
                                )
                            rebuild_all_books()
                            st.success(f"Saved `{img_path.name}` ({img_path.stat().st_size / 1024:.0f} KB), rebuilt book index & updated `README.md`!")

            # -------- BULK UPLOAD MODE --------
            else:
                st.info(f"Bulk upload mode: **{len(uploaded_files)} files** selected.")
                bulk_scan_clicked = st.button("🔍 Scan All Selected Files (Page # + Sub-topic)")
                bulk_cache = st.session_state.setdefault("bulk_det_cache", {})

                if bulk_scan_clicked:
                    prog = st.progress(0.0, text="Scanning uploaded pages...")
                    for i, uf in enumerate(uploaded_files):
                        b_key = f"{uf.name}_{uf.size}_{box_pct}_{selected_topic_label}"
                        if b_key not in bulk_cache:
                            bulk_cache[b_key] = detect_page_number_from_box(uf, box_pct=box_pct)
                            bulk_cache[f"{b_key}_sub"] = suggest_subtopic_from_image(
                                uf, selected_topic_label, subtopics
                            )
                        prog.progress((i + 1) / len(uploaded_files), text=f"Scanned {i + 1}/{len(uploaded_files)}: {uf.name}")
                    prog.empty()

                st.markdown("#### Review & Confirm Each File Before Saving")
                bulk_entries = []
                for idx_f, uf in enumerate(uploaded_files):
                    b_key = f"{uf.name}_{uf.size}_{box_pct}_{selected_topic_label}"
                    det = bulk_cache.get(b_key, {})
                    sub_sug = bulk_cache.get(f"{b_key}_sub", {})
                    fallback_name = clean_filename_label(uf.name)
                    detected_code = det.get("page")

                    bc1, bc2, bc3, bc4 = st.columns([2.2, 1.4, 2.2, 2.2])
                    if detected_code:
                        bc1.markdown(f"✅ **`{uf.name}`**  \nDetected: `{detected_code}`")
                        init_page = detected_code
                        init_title = sub_sug.get("title") or custom_title
                    else:
                        bc1.markdown(f"⚠️ **`{fallback_name}`**  \n*(page # not read — filename shown)*")
                        init_page = fallback_name
                        init_title = sub_sug.get("title") or fallback_name

                    p_val = bc2.text_input(
                        "Page #",
                        value=init_page,
                        key=f"bulk_pg_{idx_f}_{uf.name}",
                        label_visibility="collapsed",
                    ).strip()
                    t_val = bc3.text_input(
                        "Title",
                        value=init_title,
                        key=f"bulk_ti_{idx_f}_{uf.name}",
                        label_visibility="collapsed",
                    ).strip() or fallback_name

                    sug_sub = sub_sug.get("subtopic")
                    sug_sub_idx = subtopics.index(sug_sub) if sug_sub in subtopics else (
                        subtopics.index(selected_subtopic) if selected_subtopic in subtopics else 0
                    )
                    s_val = bc4.selectbox(
                        "Sub-topic",
                        subtopics,
                        index=sug_sub_idx,
                        key=f"bulk_sub_{idx_f}_{uf.name}",
                        label_visibility="collapsed",
                    )

                    bulk_entries.append((uf, p_val, t_val, s_val, fallback_name))

                if st.button(f"💾 Save All {len(uploaded_files)} Pages & Update Book", type="primary"):
                    topic_dir = NOTES_DIR / folder_name
                    images_dir = topic_dir / "images"
                    images_dir.mkdir(parents=True, exist_ok=True)

                    saved_count = 0
                    skipped = []
                    seen_in_batch = set()

                    for uf, p_val, t_val, s_val, fallback_name in bulk_entries:
                        if not re.fullmatch(r"\d{6}", p_val) or not (MIN_PAGE <= int(p_val) <= MAX_PAGE):
                            skipped.append(f"`{fallback_name}` → invalid page # `{p_val}` (must be 6 digits in 045800–055000)")
                            continue
                        if p_val in seen_in_batch:
                            skipped.append(f"`{fallback_name}` → duplicate page # `{p_val}` within this batch")
                            continue
                        existing = find_existing_page(p_val)
                        if existing:
                            where = "Trash" if existing.get("in_trash") else existing["topic"]
                            skipped.append(f"`{fallback_name}` → page # `{p_val}` already exists in **{where}**")
                            continue

                        seen_in_batch.add(p_val)
                        img_path = images_dir / f"{p_val}.jpg"
                        page_path = topic_dir / f"{p_val}.md"

                        enhance_and_compress(
                            uf,
                            img_path,
                            max_width=max_width,
                            quality=quality,
                            clean_mode=clean_mode,
                            denoise_strength=denoise_strength,
                            contrast=contrast,
                            sharpness=sharpness,
                            target_kb=target_kb,
                        )
                        page_path.write_text(
                            f"<!--\ntopic_file: {target_md_name or 'others'}\nmaps_to: {s_val}\npage_number: {p_val}\n-->\n\n# 📓 {t_val}\n",
                            encoding="utf-8",
                        )
                        if checklist_path:
                            inject_link_into_checklist(
                                checklist_path,
                                s_val,
                                p_val,
                                page_path.relative_to(BOOKS_DIR).as_posix(),
                            )
                        saved_count += 1

                    if saved_count > 0:
                        rebuild_all_books()
                        st.success(f"Successfully saved **{saved_count}** page(s), rebuilt book index & updated `README.md`!")
                    if skipped:
                        st.warning("Skipped files:\n" + "\n".join(f"- {s}" for s in skipped))

# --- TAB 4: BOOK VIEWER & INDEX ---
with tab_book:
    if unlocked:
        purged_count = purge_expired_trash()
        if purged_count > 0:
            st.info(f"Auto-purged **{purged_count}** expired page(s) older than {TRASH_RETENTION_DAYS} days from Trash.")

    all_pages = collect_all_book_pages()
    book_meta = load_book_meta()
    bookmarks = set(book_meta.get("bookmarks", []))
    page_notes = book_meta.get("notes", {})
    trash_items = load_trash_meta()

    view_mode = st.radio(
        "Book Section",
        [
            "📕 Cover Page",
            "📑 Table of Contents & Index",
            "📖 Read Book",
            f"🗑️ Trash ({len(trash_items)})",
        ],
        horizontal=True,
        key="book_section",
    )

    # ---------- 1. COVER PAGE (Read-Only) ----------
    if view_mode == "📕 Cover Page":
        first_page = all_pages[0]["code"] if all_pages else "—"
        last_page = all_pages[-1]["code"] if all_pages else "—"
        chapters_with_notes = len({p["topic"] for p in all_pages})

        st.markdown(
            f"""
            <div style="
                background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
                color: #f8fafc;
                padding: 48px 36px;
                border-radius: 16px;
                border-left: 14px solid #f59e0b;
                box-shadow: 0 12px 30px rgba(0,0,0,0.28);
                text-align: center;
                margin: 12px 0 24px 0;
            ">
                <p style="letter-spacing: 3px; text-transform: uppercase; color: #f59e0b; font-size: 0.85rem; margin-bottom: 12px;">
                    Personal AI / ML Engineering Playbook
                </p>
                <h1 style="font-size: 2.8rem; margin: 0 0 10px 0; color: #ffffff;">
                    📚 Career-Buddy
                </h1>
                <p style="font-size: 1.15rem; color: #cbd5e1; margin-bottom: 28px;">
                    Handwritten Notes &amp; Study Notebook
                </p>
                <hr style="border-color: #334155; width: 60%; margin: 20px auto;" />
                <p style="color: #94a3b8; font-size: 0.95rem; margin: 6px 0;">
                    <strong>Author:</strong> Ilori Gupta (<code>iloriguptamec24</code>)
                </p>
                <p style="color: #94a3b8; font-size: 0.95rem; margin: 6px 0;">
                    <strong>Pages:</strong> {len(all_pages)} &nbsp;|&nbsp;
                    <strong>Chapters:</strong> {chapters_with_notes} &nbsp;|&nbsp;
                    <strong>Range:</strong> <code>{first_page}</code> – <code>{last_page}</code>
                </p>
                <p style="color: #64748b; font-size: 0.85rem; margin-top: 22px;">
                    Bookmarks saved: {len(bookmarks)} &nbsp;•&nbsp; Edition 2026
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Handwritten Pages", len(all_pages))
        c2.metric("Active Chapters", chapters_with_notes)
        c3.metric("⭐ Bookmarked Pages", len(bookmarks))
        c4.metric("🗑️ Pages in Trash", len(trash_items))

    # ---------- 2. TABLE OF CONTENTS & INDEX (Read-Only) ----------
    elif view_mode == "📑 Table of Contents & Index":
        if not all_pages:
            st.info("No handwritten pages uploaded yet. Use the **Upload Notes** tab to add your first page.")
        else:
            fcol1, fcol2, fcol3 = st.columns([2, 2, 1])
            topic_filter = fcol1.selectbox("Filter Chapter", ["All"] + list(TOPICS_DROPDOWN.keys()), key="toc_topic")
            search_q = fcol2.text_input("Search Page #, Sub-topic, or Title", placeholder="e.g. 045812 or decorators")
            only_bookmarked = fcol3.checkbox("⭐ Bookmarks Only")

            filtered = all_pages
            if topic_filter != "All":
                filtered = [p for p in filtered if p["topic"] == topic_filter]
            if search_q.strip():
                q = search_q.strip().lower()
                filtered = [
                    p for p in filtered
                    if q in p["code"].lower() or q in p["title"].lower() or q in p["subtopic"].lower() or q in p["topic"].lower()
                ]
            if only_bookmarked:
                filtered = [p for p in filtered if p["code"] in bookmarks]

            st.subheader(f"Chapters Overview ({len(filtered)} matching page(s))")
            toc_rows = []
            for p in filtered:
                toc_rows.append({
                    "⭐": "⭐" if p["code"] in bookmarks else "",
                    "Page #": p["code"],
                    "Chapter": p["topic"],
                    "Sub-topic": p["subtopic"],
                    "Title": p["title"],
                    "Has Note": "📝" if page_notes.get(p["code"], "").strip() else "",
                })
            if toc_rows:
                st.dataframe(pd.DataFrame(toc_rows), use_container_width=True, hide_index=True)

                jump_code = st.selectbox(
                    "Jump straight to page",
                    [p["code"] for p in filtered],
                    format_func=lambda c: f"{c} — {next(x['title'] for x in filtered if x['code'] == c)}",
                )
                if st.button("Open Page in Reader", type="primary"):
                    st.session_state["book_idx"] = next(i for i, p in enumerate(all_pages) if p["code"] == jump_code)
                    st.info(f"Selected page **`{jump_code}`**. Switch **Book Section** above to **📖 Read Book**.")
            else:
                st.warning("No pages match your current filters.")

    # ---------- 3. BOOK READER (Reading Open, Edits Guarded) ----------
    elif view_mode == "📖 Read Book":
        if not all_pages:
            st.info("No handwritten pages uploaded yet. Use the **Upload Notes** tab to add your first page.")
        else:
            if "book_idx" not in st.session_state or st.session_state["book_idx"] >= len(all_pages):
                st.session_state["book_idx"] = 0
            if "reader_zoom" not in st.session_state:
                st.session_state["reader_zoom"] = 100

            first_code = all_pages[0]["code"]
            st.markdown(
                f"🏠 **README.md** &nbsp;|&nbsp; **📚 Read Handwritten Notes Book:** "
                f"📖 Open Master Book Index &nbsp;|&nbsp; ▶ Start Reading (Page `{first_code}`) "
                f"&nbsp;|&nbsp; **{len(all_pages)} page(s)**"
            )

            rc1, rc2, rc3, rc4, rc5, rc6 = st.columns([3.0, 1.1, 0.9, 0.8, 0.9, 1.1])
            spread_mode = rc1.radio("Layout", ["Single", "2 Pages", "3 Pages", "4 Pages"], horizontal=True)
            rotate_deg = rc2.selectbox("Rotate", [0, 90, 180, 270], format_func=lambda d: f"{d}°")

            if rc3.button("➖ Zoom", use_container_width=True):
                st.session_state["reader_zoom"] = max(40, st.session_state["reader_zoom"] - 15)
                st.rerun()
            if rc4.button("100%", use_container_width=True):
                st.session_state["reader_zoom"] = 100
                st.rerun()
            if rc5.button("➕ Zoom", use_container_width=True):
                st.session_state["reader_zoom"] = min(250, st.session_state["reader_zoom"] + 15)
                st.rerun()

            jump_sel = rc6.selectbox(
                "Go to #",
                list(range(len(all_pages))),
                index=st.session_state["book_idx"],
                format_func=lambda i: all_pages[i]["code"],
            )
            if jump_sel != st.session_state["book_idx"]:
                st.session_state["book_idx"] = jump_sel
                st.rerun()

            img_width_pct = st.session_state["reader_zoom"]
            st.caption(f"Current Zoom: **{img_width_pct}%**  •  Layout: **{spread_mode}**")

            idx = st.session_state["book_idx"]
            step_map = {"Single": 1, "2 Pages": 2, "3 Pages": 3, "4 Pages": 4}
            step = step_map[spread_mode]

            n1, n2, n3, n4, n5 = st.columns([1, 1, 3, 1, 1])
            if n1.button("⏮ First", disabled=idx == 0, use_container_width=True):
                st.session_state["book_idx"] = 0
                st.rerun()
            if n2.button("⬅ Prev", disabled=idx == 0, use_container_width=True):
                st.session_state["book_idx"] = max(0, idx - step)
                st.rerun()
            n3.markdown(
                f"<div style='text-align:center; padding-top:8px;'>"
                f"<strong>Position {idx + 1} / {len(all_pages)}</strong> &nbsp;•&nbsp; "
                f"Page <code>{all_pages[idx]['code']}</code></div>",
                unsafe_allow_html=True,
            )
            if n4.button("Next ➡", disabled=idx + step >= len(all_pages), use_container_width=True):
                st.session_state["book_idx"] = min(len(all_pages) - 1, idx + step)
                st.rerun()
            if n5.button("Last ⏭", disabled=idx >= len(all_pages) - 1, use_container_width=True):
                st.session_state["book_idx"] = len(all_pages) - 1
                st.rerun()

            st.progress((idx + 1) / len(all_pages))

            def render_single_page(p_info: dict):
                is_bm = p_info["code"] in bookmarks

                st.markdown(
                    f"""
                    <div style="
                        background: #0f172a;
                        color: #f8fafc;
                        padding: 12px 16px;
                        border-radius: 10px;
                        border-left: 6px solid #f59e0b;
                        margin-bottom: 10px;
                    ">
                        <div style="font-size: 0.85rem; color: #f59e0b; font-weight: 600; letter-spacing: 0.5px;">
                            CHAPTER: {p_info['topic']} &nbsp;&bull;&nbsp; SUB-TOPIC: {p_info['subtopic']}
                        </div>
                        <div style="font-size: 1.2rem; font-weight: 700; margin-top: 2px;">
                            {'⭐ ' if is_bm else ''}Page {p_info['code']} — {p_info['title']}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                if p_info["img_path"].exists():
                    img = Image.open(p_info["img_path"])
                    if rotate_deg != 0:
                        img = img.rotate(-rotate_deg, expand=True)
                    base_w_map = {1: 880, 2: 560, 3: 390, 4: 300}
                    base_w = base_w_map[step]
                    display_w = int(base_w * (img_width_pct / 100))
                    st.image(img, width=display_w)
                else:
                    st.warning(f"Image file `{p_info['img_path']}` not found.")

                b1, b2, b3 = st.columns([1, 1, 1])
                if p_info["img_path"].exists():
                    b2.download_button(
                        "📥 Download Scan",
                        data=p_info["img_path"].read_bytes(),
                        file_name=p_info["img_path"].name,
                        mime="image/jpeg",
                        key=f"dl_{p_info['code']}",
                        use_container_width=True,
                    )

                if unlocked:
                    bm_label = "Remove Bookmark" if is_bm else "⭐ Bookmark Page"
                    if b1.button(bm_label, key=f"bm_{p_info['code']}", use_container_width=True):
                        if is_bm:
                            bookmarks.discard(p_info["code"])
                        else:
                            bookmarks.add(p_info["code"])
                        book_meta["bookmarks"] = sorted(bookmarks)
                        save_book_meta(book_meta)
                        st.rerun()

                    confirm_key = f"confirm_del_{p_info['code']}"
                    if b3.button("🗑️ Delete Page", key=f"del_{p_info['code']}", use_container_width=True):
                        st.session_state[confirm_key] = True

                    if st.session_state.get(confirm_key):
                        st.warning(
                            f"Are you sure you want to mark **Page `{p_info['code']}`** as deleted? "
                            f"It will move to **Trash** and can be recovered for **{TRASH_RETENTION_DAYS} days**."
                        )
                        cc1, cc2 = st.columns(2)
                        if cc1.button(
                            "✅ Yes, Move to Trash",
                            key=f"yes_del_{p_info['code']}",
                            type="primary",
                            use_container_width=True,
                        ):
                            st.session_state[confirm_key] = False
                            soft_delete_book_page(p_info)
                            st.session_state["book_idx"] = max(0, idx - 1)
                            st.success(f"Page **`{p_info['code']}`** moved to Trash.")
                            st.rerun()
                        if cc2.button("✖ Cancel", key=f"no_del_{p_info['code']}", use_container_width=True):
                            st.session_state[confirm_key] = False
                            st.rerun()

                    with st.expander("✏️ Update Chapter / Sub-topic / Title"):
                        topic_keys = list(TOPICS_DROPDOWN.keys())
                        cur_topic_idx = topic_keys.index(p_info["topic"]) if p_info["topic"] in topic_keys else 0
                        new_topic_lbl = st.selectbox(
                            "Chapter",
                            topic_keys,
                            index=cur_topic_idx,
                            key=f"ed_topic_{p_info['code']}",
                        )
                        new_md_name, _ = TOPICS_DROPDOWN[new_topic_lbl]
                        new_checklist_path = BOOKS_DIR / new_md_name if new_md_name else None
                        new_sub_opts = (
                            [it["title"] for it in get_checklist_items(new_checklist_path)]
                            if new_checklist_path
                            else ["General / Unmapped"]
                        ) or ["General / Unmapped"]
                        cur_sub_idx = new_sub_opts.index(p_info["subtopic"]) if p_info["subtopic"] in new_sub_opts else 0
                        new_sub_lbl = st.selectbox(
                            "Sub-topic",
                            new_sub_opts,
                            index=cur_sub_idx,
                            key=f"ed_sub_{p_info['code']}",
                        )
                        new_title_val = st.text_input(
                            "Page Title",
                            value=p_info["title"],
                            key=f"ed_title_{p_info['code']}",
                        )
                        if st.button("Save Chapter / Sub-topic Changes", key=f"ed_save_{p_info['code']}", type="primary"):
                            update_page_chapter_and_subtopic(
                                p_info,
                                new_topic_label=new_topic_lbl,
                                new_subtopic=new_sub_lbl,
                                new_title=new_title_val.strip() or p_info["title"],
                            )
                            st.success(f"Updated page **`{p_info['code']}`** → **{new_topic_lbl}** / **{new_sub_lbl}**.")
                            st.rerun()

                    existing_note = page_notes.get(p_info["code"], "")
                    new_note = st.text_area(
                        "Margin Note / Key Takeaway",
                        value=existing_note,
                        height=90,
                        key=f"note_txt_{p_info['code']}",
                    )
                    if st.button("Save Margin Note", key=f"save_note_{p_info['code']}"):
                        page_notes[p_info["code"]] = new_note
                        book_meta["notes"] = page_notes
                        save_book_meta(book_meta)
                        st.success(f"Saved note for page `{p_info['code']}`.")
                else:
                    existing_note = page_notes.get(p_info["code"], "").strip()
                    if existing_note:
                        st.info(f"📝 **Margin Note:** {existing_note}")
                    st.caption("🔒 Unlock Admin Access in the sidebar to bookmark, edit, delete, or add margin notes.")

            visible_pages = all_pages[idx : idx + step]
            if len(visible_pages) > 1:
                cols = st.columns(len(visible_pages))
                for col, p_item in zip(cols, visible_pages):
                    with col:
                        render_single_page(p_item)
            else:
                render_single_page(visible_pages[0])

    # ---------- 4. TRASH / RECYCLE BIN (Edit Guarded) ----------
    else:
        if not unlocked:
            st.warning("🔒 Read-only mode. Enter the 15-character admin password in the sidebar to manage Trash.")
        else:
            trash_items = load_trash_meta()
            if not trash_items:
                st.info(f"Trash is empty. Deleted pages stay here for {TRASH_RETENTION_DAYS} days before permanent removal.")
            else:
                st.caption(f"Pages are automatically permanently deleted after **{TRASH_RETENTION_DAYS} days**.")

                sorted_codes = sorted(trash_items.keys())
                tb1, tb2, tb3, tb4 = st.columns([1.4, 1.8, 1.8, 1.8])
                select_all = tb1.checkbox("Select All", key="trash_select_all")

                for code in sorted_codes:
                    chk_key = f"trash_chk_{code}"
                    if select_all:
                        st.session_state[chk_key] = True
                    elif chk_key not in st.session_state:
                        st.session_state[chk_key] = False

                selected_codes = [c for c in sorted_codes if st.session_state.get(f"trash_chk_{c}", False)]

                if tb2.button(
                    f"♻️ Recover Selected ({len(selected_codes)})",
                    disabled=not selected_codes,
                    use_container_width=True,
                ):
                    for code in selected_codes:
                        recover_book_page(code)
                        st.session_state.pop(f"trash_chk_{code}", None)
                    st.success(f"Recovered **{len(selected_codes)}** page(s)!")
                    st.rerun()

                if tb3.button(
                    f"🔥 Delete Selected ({len(selected_codes)})",
                    disabled=not selected_codes,
                    use_container_width=True,
                ):
                    st.session_state["confirm_trash_bulk_del"] = True

                if tb4.button("🧹 Empty Trash", use_container_width=True):
                    st.session_state["confirm_empty_trash"] = True

                if st.session_state.get("confirm_trash_bulk_del"):
                    st.error(
                        f"Permanently delete **{len(selected_codes)}** selected page(s)? This cannot be undone."
                    )
                    bc1, bc2 = st.columns(2)
                    if bc1.button("Confirm Delete Selected", type="primary", use_container_width=True):
                        for code in selected_codes:
                            permanently_delete_from_trash(code)
                            st.session_state.pop(f"trash_chk_{code}", None)
                        st.session_state["confirm_trash_bulk_del"] = False
                        st.success(f"Permanently deleted **{len(selected_codes)}** page(s).")
                        st.rerun()
                    if bc2.button("Cancel Bulk Delete", use_container_width=True):
                        st.session_state["confirm_trash_bulk_del"] = False
                        st.rerun()

                if st.session_state.get("confirm_empty_trash"):
                    st.error(
                        f"Permanently delete **ALL {len(trash_items)}** page(s) in Trash? This cannot be undone."
                    )
                    ec1, ec2 = st.columns(2)
                    if ec1.button("Yes, Empty Trash", type="primary", use_container_width=True):
                        removed = empty_all_trash()
                        for code in sorted_codes:
                            st.session_state.pop(f"trash_chk_{code}", None)
                        st.session_state["confirm_empty_trash"] = False
                        st.success(f"Trash emptied — permanently deleted **{removed}** page(s).")
                        st.rerun()
                    if ec2.button("Cancel Empty Trash", use_container_width=True):
                        st.session_state["confirm_empty_trash"] = False
                        st.rerun()

                st.divider()

                for code in sorted_codes:
                    entry = trash_items[code]
                    days_left = days_remaining_in_trash(entry["deleted_at"])
                    t0, t1, t2, t3, t4 = st.columns([0.5, 3.8, 1.7, 1.1, 1.1])
                    t0.checkbox("Select", key=f"trash_chk_{code}", label_visibility="collapsed")
                    t1.markdown(
                        f"**Page `{code}`** — {entry['title']}  \n"
                        f"Chapter: `{entry['topic']}` • Sub-topic: `{entry['subtopic']}`"
                    )
                    t2.markdown(f"⏳ **{days_left} day(s)** left")
                    if t3.button("♻️ Recover", key=f"rec_{code}", use_container_width=True):
                        recover_book_page(code)
                        st.session_state.pop(f"trash_chk_{code}", None)
                        st.success(f"Recovered page **`{code}`** back to **{entry['topic']}**!")
                        st.rerun()
                    if t4.button("🔥 Delete", key=f"perm_{code}", use_container_width=True):
                        st.session_state[f"confirm_perm_{code}"] = True

                    if st.session_state.get(f"confirm_perm_{code}"):
                        st.error(f"Permanently delete **Page `{code}`**? This cannot be undone.")
                        pc1, pc2 = st.columns(2)
                        if pc1.button(
                            "Confirm Permanent Delete",
                            key=f"yes_perm_{code}",
                            type="primary",
                            use_container_width=True,
                        ):
                            st.session_state[f"confirm_perm_{code}"] = False
                            permanently_delete_from_trash(code)
                            st.session_state.pop(f"trash_chk_{code}", None)
                            st.success(f"Permanently deleted page **`{code}`**.")
                            st.rerun()
                        if pc2.button("Cancel", key=f"no_perm_{code}", use_container_width=True):
                            st.session_state[f"confirm_perm_{code}"] = False
                            st.rerun()

# --- TAB 5: SYNC & REBUILD (Write Actions Guarded) ---
with tab_sync:
    st.subheader("Maintenance & Git Sync")
    if not unlocked:
        st.info("🔒 Unlock Admin Access in the sidebar to update `README.md` or rebuild book indexes.")
    else:
        col_a, col_b = st.columns(2)
        if col_a.button("Update README.md Dashboard", type="primary"):
            sync_readme_dashboard(df, totals)
            st.success("`README.md` progress dashboard updated!")
        if col_b.button("Rebuild Master Book & Topic Indexes"):
            rebuild_all_books()
            st.success("`BOOK_INDEX.md`, all topic `README.md` indexes, and `README.md` banner rebuilt!")

    st.divider()
    st.subheader("Local Git Status")
    try:
        status_out = subprocess.check_output(["git", "status", "--short"], text=True, stderr=subprocess.STDOUT)
        st.code(status_out or "Working tree clean.", language="text")
    except Exception as e:
        st.warning(f"Could not run git status: {e}")