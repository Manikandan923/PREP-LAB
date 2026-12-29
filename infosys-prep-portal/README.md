# Infosys SE Preparation & Coding Portal

A full-stack practice platform for Infosys SE preparation.

## Stack
- Frontend: Vue 3 + Vite + Axios
- Backend: FastAPI + SQLAlchemy + JWT
- Database: MySQL 8
- Code execution: isolated executor service boundary (Docker recommended)
- Languages planned: Python, Java, C, C++, JavaScript, SQL

## Features
- Round 1: DSA, Python, SQL, aptitude, logical reasoning, coding tests
- Every coding problem has constraints, visible samples, progressive hints, explanations, and hidden test cases
- Hidden tests are never returned by the API
- Submission history and progress tracking
- Round 2: technical interview, project, HR and mock interview modules
- Admin APIs for problem/test-case management
- Compiler API designed so arbitrary code is never executed inside the FastAPI process

## Quick start

### 1. Database
Create MySQL database and run `database/schema.sql` and `database/seed.sql`.
For an existing installation, apply additive migrations in order, including
`database/migrations/003_user_resumes.sql` before using Resume Builder and
`database/migrations/004_company_practice_portals.sql` for company portals, then
`database/migrations/005_advanced_problem_difficulty.sql` to add the Advanced
problem difficulty.

### 2. Backend
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```

Password recovery requires SMTP configuration. Set `SMTP_HOST`, `SMTP_FROM_EMAIL`, and, when required by your provider, `SMTP_USERNAME` and `SMTP_PASSWORD` in `backend/.env`. Port 587 with STARTTLS is the default; set `SMTP_USE_SSL=true` for implicit TLS. `FRONTEND_BASE_URL` must be the URL the user can open to complete the reset. Docker Compose reads the corresponding SMTP variables from the host environment or project `.env` file. Until mail is configured, the recovery endpoint reports that reset email is unavailable.

The Resume Builder is available inside **Profile** after login. It imports saved profile facts, allows a customized resume to be saved separately, previews ATS-friendly, Modern Professional, and Developer templates, and downloads selectable-text A4 PDF files. The saved-resume API is authenticated and scopes each resume to the current user. In local SQLite development, SQLAlchemy creates new tables on startup; existing MySQL databases should use the migration above.

Run resume PDF/service tests from `backend`:
```powershell
pytest tests/test_resume_service.py
```

### 3. Frontend
```powershell
cd frontend
npm install
npm run dev
```

The frontend expects the API at `http://localhost:8000/api`.

### Company practice content
After applying the schema, import the reviewed coding bank and populate the
company portal/question mappings from the existing problem records:

```powershell
cd backend
python -m app.seed
```

This registers Infosys, TCS, Accenture, Capgemini, Cognizant, Wipro, and General
Coding Practice. The company-style bank includes exclusive, original practice
problems for every portal, organized as Easy, Medium, Hard, and Advanced. The
first curated batch adds 25 authored problems per difficulty (100 per portal).
The requested target is 100 authored problems per difficulty; the remaining
curated batches are not included yet. The seed validates the first-batch
minimum of 25 at each difficulty before importing. It does not claim the
questions appeared in any company's actual recruitment exam. Counts and
completion percentages are computed from each portal's own active question
assignments. Seeding is repeatable and refreshes those assignments.

## Company practice and code execution
The Dashboard's company portals show live counts and user completion for each
portal's assigned practice questions. Existing MySQL installations should apply
the migrations listed above before seeding. SQLite development databases are
upgraded by the seed command.

Code run and submit requests are delegated to a separately deployed Judge0
instance; the FastAPI process never executes submitted source code. Configure
Judge0 with the environment variables listed in `backend/.env.example` and
review `executor/README.md` before enabling submissions. Use an
operator-controlled instance with network access disabled on workers. The
backend remains in safe-failure mode until Judge0 and its language IDs are
configured.
