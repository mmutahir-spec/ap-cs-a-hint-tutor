# AP CS A Hint Tutor

A free starter project: React + Vite frontend, Python + FastAPI backend, SQLite session history, and a rule-based demo hint engine. No AI API key or paid service is needed for this first version.

## Requirements
- Python 3.10+
- Node.js 18+
- npm

## Run the backend
From the project folder:
```bash
cd backend
python -m venv .venv
```
Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
macOS/Linux: `source .venv/bin/activate`

Then:
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```
API docs: http://127.0.0.1:8000/docs

## Run the frontend
In a second terminal:
```bash
cd frontend
npm install
npm run dev
```
Open the local URL Vite prints, usually http://localhost:5173.

## Next steps
1. Try the sample Java loop and request hints at levels 1, 2, and 3.
2. Replace the demo hint engine with an AI API later; keep API keys on the backend.
3. Add automated tests, then publish the project to GitHub.
4. Deploy only after the local version works.

Do not enter real student names, grades, school records, or other identifying information. The prototype stores submitted code and questions locally in SQLite.
