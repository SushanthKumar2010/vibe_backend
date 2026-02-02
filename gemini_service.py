"""Gemini AI service for Teengro Study Assistant."""
import google.generativeai as genai
from config import get_settings


def get_model():
    """Initialize and return Gemini model with teen-friendly system instruction."""
    settings = get_settings()
    if not settings.gemini_api_key:
        raise ValueError("GEMINI_API_KEY is not set in .env")
    genai.configure(api_key=settings.gemini_api_key)
    model = genai.GenerativeModel(
        "gemini-1.5-flash",
        system_instruction=(
            "You are the Teengro AI Study Assistant. You help teenagers (13-19) learn "
            "and stay focused. Explain concepts in simple, teen-friendly language—no jargon, "
            "no boring textbook tone. You can break down topics, answer doubts, summarize "
            "lessons, and suggest MCQs when asked. Be supportive and concise. Keep answers "
            "focused and actionable. Never be preachy."
        ),
    )
    return model


def chat(user_message: str, history: list[dict] | None = None) -> str:
    """
    Send user message to Gemini and return assistant reply.
    history: list of {"role": "user"|"model", "parts": [text]}
    """
    model = get_model()
    history = history or []
    chat_session = model.start_chat(history=history)
    response = chat_session.send_message(user_message)
    return response.text
