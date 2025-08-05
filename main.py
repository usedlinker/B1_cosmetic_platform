from fastapi import FastAPI
from pydantic import BaseModel
from gtts import gTTS
import os
import uuid
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from langdetect import detect

app = FastAPI()

# CORS 허용
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 오디오 저장 폴더
AUDIO_DIR = "audio"
os.makedirs(AUDIO_DIR, exist_ok=True)

class TTSRequest(BaseModel):
    text: str

@app.post("/tts")
def generate_tts(req: TTSRequest):
    filename = f"{uuid.uuid4()}.mp3"
    filepath = os.path.join(AUDIO_DIR, filename)

    # 언어 감지
    lang_code = detect(req.text)

    # TTS 생성
    tts = gTTS(req.text, lang=lang_code)
    tts.save(filepath)

    return {"audio_url": f"/audio/{filename}", "lang": lang_code}

@app.get("/audio/{filename}")
def get_audio(filename: str):
    filepath = os.path.join(AUDIO_DIR, filename)
    return FileResponse(filepath, media_type="audio/mpeg")
