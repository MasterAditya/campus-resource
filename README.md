# Smart Campus Management System (campus-resource)

A lightweight **FastAPI + Jinja2 + SQLAlchemy (SQLite)** web app for managing and visualizing campus resources (blocks, classrooms, faculty, courses) with simple analytics such as **classroom utilization**, **faculty workload**, and generated **insights/alerts**.

Repository: https://github.com/MasterAditya/campus-resource

---

## Features

- **Dashboard UI** (server-rendered with Jinja2 + Tailwind CDN)
  - Summary cards for Blocks, Classrooms, Faculty, and total enrolled Students
  - Classroom utilization cards with filters (high/optimal/low)
  - Faculty workload list with search
  - Insights panel (alerts) generated from utilization/workload

- **Course management**
  - Add a course (name, enrolled count, faculty, classroom)
  - Delete a course

- **Analytics**
  - Classroom utilization % = total enrolled in that classroom / capacity
  - Faculty workload = number of courses + total students
  - Simple rule-based insights (high utilization / underutilized / overloaded faculty)

- **Database**
  - SQLite database file: `campus_system/campus.db`
  - Auto-creates tables on startup
  - Seeds example data on first run

---

## Project structure

- `campus_system/main.py` — FastAPI app, routes, startup init + seeding, template rendering
- `campus_system/database.py` — SQLAlchemy engine/session + DB init helpers (SQLite)
- `campus_system/models.py` — SQLAlchemy ORM models: `Block`, `Classroom`, `Faculty`, `Course`
- `campus_system/services/analytics.py` — analytics + insight generation helpers
- `campus_system/templates/` — Jinja2 templates (`base.html`, `dashboard.html`)
- `campus_system/static/` — static assets (mounted at `/static`) (may be empty)
- `setup-project.py` — helper script that creates the initial folder/file structure

---

## Requirements

This repo doesn’t include a `requirements.txt` / `pyproject.toml`, but based on the code you’ll need at least:

- `fastapi`
- `uvicorn`
- `jinja2`
- `sqlalchemy`
- `python-multipart` (required by FastAPI to handle `Form(...)`)

---

## How to run (recommended)

### 1) Create and activate a virtual environment

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
```

### 2) Install dependencies

```bash
pip install fastapi uvicorn jinja2 sqlalchemy python-multipart
```

### 3) Start the server

Run from the **`campus_system/`** directory so the SQLite relative path (`./campus.db`) works as expected:

```bash
cd campus_system
uvicorn main:app --reload
```

Then open:

- http://127.0.0.1:8000

---

## Usage

### Dashboard
Visiting `/` renders the dashboard (`templates/dashboard.html`) showing:

- Blocks, classrooms, faculty, student totals
- Utilization and workload panels
- Insights (alerts) if any rules trigger

### Add a course
Use the **“Add Course”** button on the dashboard (opens a modal). Submits:

- `POST /add-course`

### Delete a course
Dashboard course list includes delete actions that submit:

- `POST /delete-course/{course_id}`

---

## Data model (high level)

- **Block** has many **Classroom**
- **Classroom** belongs to a **Block**, and has many **Course**
- **Faculty** has many **Course**
- **Course** belongs to a **Faculty** and a **Classroom**

---

## Notes / Improvements (optional)

- Consider adding a `requirements.txt` for reproducible setup.
- Don’t commit `venv/`, `__pycache__/`, and `campus.db` to git (add a `.gitignore`).
- SQLite path is relative to the working directory (`sqlite:///./campus.db`), so running from `campus_system/` is important unless you change the DB path.

---

## License

MIT License (see `LICENSE`).