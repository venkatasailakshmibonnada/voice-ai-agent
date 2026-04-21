from fastapi import APIRouter, UploadFile, File
import time

from backend.services.stt_service import speech_to_text
from backend.core.agent import agent
from backend.services.tts_service import text_to_speech

router = APIRouter()

@router.post("/voice")
async def voice_agent(file: UploadFile = File(...)):

    start = time.time()

    text = speech_to_text(file.file)

    response = agent(text, user_id="user1")

    text_to_speech(response)

    latency = (time.time() - start) * 1000

    return {
        "user_text": text,
        "response": response,
        "latency_ms": latency
    }