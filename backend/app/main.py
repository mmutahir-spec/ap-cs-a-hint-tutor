from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .database import initialize_database, save_session, get_recent_sessions
from .hint_engine import generate_hint, basic_code_checks
from .models import HintRequest, HintResponse

app = FastAPI(title="AP CS A Hint Tutor API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True, allow_methods=["*"], allow_headers=["*"]
)

@app.on_event("startup")
def startup():
    initialize_database()

@app.get("/api/health")
def health():
    return {"status": "ok", "mode": "demo"}

@app.post("/api/hint", response_model=HintResponse)
def create_hint(request: HintRequest):
    if not request.code.strip() or not request.question.strip():
        raise HTTPException(status_code=422, detail="Enter both Java code and a question.")
    hint = generate_hint(request.code, request.question, request.level)
    notes = basic_code_checks(request.code)
    if notes and request.level == 1:
        hint = notes[0] + " " + hint
    session_id = save_session(request.question, request.code, hint, request.level)
    return HintResponse(hint=hint, level=request.level, session_id=session_id)

@app.get("/api/sessions")
def recent_sessions():
    return {"sessions": get_recent_sessions()}
