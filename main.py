import os
import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
GEMINI_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"

app = FastAPI(title="AGRI VOICE - Farming Assistant")

class AskRequest(BaseModel):
    question: str
    language: str = "English"

@app.get("/")
async def home():
    return FileResponse("static/index.html")

@app.post("/ask")
async def ask(request: AskRequest):
    if not GEMINI_API_KEY:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY is missing. Add it to your .env file.")
    question = request.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Please type or speak a farming question.")

    language = request.language if request.language in ["English", "Tamil", "Hindi"] else "English"
    prompt = f"""
You are AGRI VOICE, a friendly farming information assistant.
Answer the farmer in {language}. Use simple, clear language and practical general guidance.
The farmer's question is: {question}

Important safety and accuracy rules:
- Do not invent local weather, soil test results, crop disease diagnosis, or government scheme eligibility.
- If important details are missing, ask a short follow-up question.
- For pesticide, herbicide, fertilizer chemical mixing, or application dosage questions, do not provide exact hazardous recipes or dosages. Advise the farmer to follow the product label and consult a qualified local agricultural officer or agronomist.
- For serious crop disease or pest problems, recommend confirming the issue with a local agricultural expert.
- Be respectful and concise.
"""
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": GEMINI_API_KEY
    }
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.4, "maxOutputTokens": 900}
    }

    try:
        async with httpx.AsyncClient(timeout=45.0) as client:
            response = await client.post(GEMINI_URL, headers=headers, json=payload)
        if response.status_code >= 400:
            try:
                message = response.json().get("error", {}).get("message", response.text)
            except Exception:
                message = response.text
            raise HTTPException(status_code=response.status_code, detail=f"Gemini API error: {message}")

        data = response.json()
        parts = data.get("candidates", [{}])[0].get("content", {}).get("parts", [])
        answer = "\n".join(part.get("text", "") for part in parts if part.get("text"))
        if not answer:
            raise HTTPException(status_code=502, detail="Gemini returned an empty answer. Please try again.")
        return {"answer": answer}
    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="The AI service took too long. Please try again.")
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Server error: {str(exc)}")

app.mount("/static", StaticFiles(directory="static"), name="static")
