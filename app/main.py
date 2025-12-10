from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from urllib.parse import quote

from app.downloader import download_audio_to_memory

app = FastAPI()


class YouTubeURL(BaseModel):
    url: str


@app.post("/download")
async def download_song(data: YouTubeURL):
    print("URL recibida:", data.url)
    try:
        buffer, filename = download_audio_to_memory(data.url)

        filename_ascii = filename.encode("ascii", "ignore").decode()
        filename_utf8 = quote(filename)

        headers = {
            "Content-Disposition":
                f"attachment; filename=\"{filename_ascii}\"; filename*=UTF-8''{filename_utf8}"
        }

        return StreamingResponse(
            buffer,
            media_type="audio/mpeg",
            headers=headers,
        )

    except Exception as e:
        print("Error:", e)
        raise HTTPException(status_code=400, detail=str(e))
