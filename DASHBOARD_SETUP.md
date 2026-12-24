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
---

## 2. Add Markers to README.md
Add this section wherever you want the progress table to appear in your root README.md:Progress Dashboard

<!-- DASHBOARD_START -->
<!-- DASHBOARD_END -->
Note: Do not remove or rename the <!-- DASHBOARD_START --> and <!-- DASHBOARD_END --> comments. The script replaces everything between them on each run.

## 3. Create scripts/update_dashboard.py
Create the scripts/ folder and save the following script as scripts/update_dashboard.py:

## 4. Automate with GitHub Actions
Save the following file as .github/workflows/update-dashboard.yml:

## 5. How to Use & Update Statuses
Tag Formatting: End each bullet item in 01-career-book/*.md with one of these three tags:

`🟡 Open`

`🔵 In Progress`

`🟢 Done`

Automatic Updates: Commit and push any change in 01-career-book/ to main. GitHub Actions will run scripts/update_dashboard.py and auto-commit the updated table in README.md.

Manual Run (Local):

Bash
python scripts/update_dashboard.py
Adding a New Topic File: Any new .md file placed inside 01-career-book/ is automatically picked up at the bottom of the table with - as its number. To assign it a fixed position and number, add a tuple (filename, number, title) to TOPIC_ORDER in scripts/update_dashboard.py.
