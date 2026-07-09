# EduGenie - Learn Smarter with AI

EduGenie is a production-ready, AI-powered educational SaaS platform designed to assist students, teachers, self-learners, and competitive exam aspirants. Utilizing Google Gemini API for natural language processing, EduGenie features interactive Q&A solving, custom quiz generation, concept simplification, flashcard creation, textbook summarizers, and master learning roadmaps.

The project is structured with a modular **FastAPI** backend and an advanced, responsive glassmorphic **Single Page Application (SPA)** dashboard.

---

## 🛠️ Technology Stack

- **Frontend**: HTML5, CSS3 (Glassmorphism), Vanilla JS (SPA State Architecture), Particles.js, Font Awesome, Bootstrap 5, Chart.js.
- **Backend**: Python, FastAPI, SQLAlchemy ORM, Pydantic v2, JWT Security, Jinja2 Templates.
- **AI Integration**: Google Generative AI (Gemini-1.5-flash / Gemini-1.5-pro) with fallback mock engines for local testing.
- **Deployment**: Docker, Docker Compose, SQLite (auto-migration ready).

---

## 📂 Project Directory Structure

```plaintext
edugenie/
├── main.py                 # FastAPI application initialization & routing setup
├── config.py               # Pydantic BaseSettings class
├── database.py             # SQLite connection & session pools
├── models.py               # Relational SQL schemas
├── schemas.py              # Request & Response payload validators
├── requirements.txt        # Backend dependencies
├── .env                    # System configurations (git-ignored)
├── .env.example            # Environment template config
├── Dockerfile              # Container parameters
├── docker-compose.yml      # Service docker definition
│
├── utils/
│   ├── __init__.py
│   └── security.py         # Passwords, JWT operations, authentication dependencies
│
├── services/
│   ├── __init__.py
│   └── ai_service.py       # Prompt templates & Gemini API wrapper
│
├── routes/
│   ├── __init__.py
│   ├── auth_routes.py      # Registration, streaks, profile operations
│   ├── ai_routes.py        # Chat, roadmaps, quizzes, homework APIs
│   ├── db_routes.py        # Saved notes, bookmarks, activity, user settings
│   └── admin_routes.py     # Analytics & audit logging
│
├── templates/
│   ├── index.html          # Dynamic landing page (Navbar, FAQ, Contact, login modals)
│   └── dashboard.html      # Glassmorphic user study center workspace
│
└── static/
    ├── css/
    │   └── style.css       # Glow colors, floating shapes, themes, layouts
    ├── js/
    │   ├── main.js         # State controller, dynamic tabs, stream-mock, Chart binding
    │   └── particles-config.js # Floating particle canvas values
```

---

## 🚀 Installation & Local Running Guide

### Prerequisites
- Python 3.10 or 3.11 installed.

### Step 1: Clone or Copy Files
Navigate to the project root directory `scratch/edugenie`.

### Step 2: Virtual Environment Setup
Initialize a virtual python environment:
```bash
# On Windows PowerShell
python -m venv venv
venv\Scripts\Activate.ps1

# On Linux or macOS
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Dependencies Installation
```bash
pip install -r requirements.txt
```

### Step 4: Configuration Setup
Copy `.env.example` to `.env` and fill in your Gemini API key:
```ini
DATABASE_URL=sqlite:///./edugenie.db
SECRET_KEY=949f2b347209ae84d2938e21a293b4aef9e2819cd30ef30aee4919cbcd3f39a0
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440
GEMINI_API_KEY=AIzaSyYourGeminiApiKeyHere
```
*Note: If `GEMINI_API_KEY` is left blank, the application will automatically enter **Demo Mode** and return realistic, structured mock responses so you can still test every feature (roadmaps, quizzes, flashcards) without crashing.*

### Step 5: Run Application
```bash
uvicorn main:app --reload
```
Navigate to **`http://localhost:8000`** in your browser.

---

## 🔑 Pre-seeded Accounts (For Testing & Demo)

To make manual verification extremely easy, the database is pre-seeded with two accounts on startup:

1. **Student Account** (Standard Dashboard access)
   - **Email**: `demo@edugenie.com`
   - **Password**: `password123`
2. **Admin Account** (Includes Admin Panel link with Charts and audit logs)
   - **Email**: `admin@edugenie.com`
   - **Password**: `admin123`

---

## 🐳 Docker Deployment Guide

To deploy the stack instantly using Docker:

1. Make sure you have Docker and Docker Compose installed.
2. Build and launch the container:
   ```bash
   docker-compose up --build
   ```
3. The platform will boot up at `http://localhost:8000`.
