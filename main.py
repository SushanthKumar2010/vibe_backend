"""Teengro API - Python backend with Gemini AI (Render-ready)."""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from gemini_service import chat as gemini_chat
from config import get_settings

app = FastAPI(
    title="Teengro API",
    description="Teen-focused AI learning & productivity platform",
    version="1.0.0",
)

_origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]


def _cors_origins():
    settings = get_settings()
    if settings.frontend_url:
        return _origins + [settings.frontend_url.rstrip("/")]
    return _origins


app.add_middleware(
    CORSMiddleware,
    allow_origins=_cors_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatMessage(BaseModel):
    role: str  # "user" | "model"
    parts: list[str]


class ChatRequest(BaseModel):
    message: str
    history: list[ChatMessage] | None = None


class ChatResponse(BaseModel):
    reply: str


@app.get("/")
def root():
    return {"app": "Teengro", "status": "ok"}


@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """Send a message to the AI Study Assistant (Gemini)."""
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    history = None
    if request.history:
        history = [{"role": m.role, "parts": m.parts} for m in request.history]
    try:
        reply = gemini_chat(request.message, history=history)
        return ChatResponse(reply=reply)
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI error: {str(e)}")
