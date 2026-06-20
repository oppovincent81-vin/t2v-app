import os
import uuid
import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI(title="Text to Video API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("videos", exist_ok=True)
app.mount("/videos", StaticFiles(directory="videos"), name="videos")

HF_TOKEN = os.getenv("HF_TOKEN", "")
HF_API_URL = "https://api-inference.huggingface.co/models/Wan-AI/Wan2.1-T2V-1.3B"


class VideoRequest(BaseModel):
    prompt: str


@app.get("/")
def root():
    return {"status": "ok", "message": "Text to Video API is running"}


@app.post("/generate")
async def generate_video(req: VideoRequest):
    if not HF_TOKEN:
        raise HTTPException(status_code=500, detail="HF_TOKEN not set")

    headers = {"Authorization": f"Bearer {HF_TOKEN}"}
    payload = {"inputs": req.prompt}

    async with httpx.AsyncClient(timeout=300) as client:
        response = await client.post(HF_API_URL, headers=headers, json=payload)

    if response.status_code != 200:
        raise HTTPException(
            status_code=response.status_code,
            detail=f"HuggingFace error: {response.text}"
        )

    filename = f"{uuid.uuid4()}.mp4"
    filepath = f"videos/{filename}"
    with open(filepath, "wb") as f:
        f.write(response.content)

    return {"video_url": f"/videos/{filename}"}
