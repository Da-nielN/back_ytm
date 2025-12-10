import yt_dlp
from io import BytesIO
import os
import tempfile
import re


def safe_filename(name: str) -> str:
    """Reemplaza caracteres ilegales o no ASCII por guiones."""
    name = re.sub(r'[\\/*?:"<>|]', "-", name)
    name = re.sub(r"[^\x00-\x7F]+", "-", name)
    return name.strip()


def download_audio_to_memory(youtube_url: str) -> tuple[BytesIO, str]:
    """
    Descarga audio desde YouTube y lo convierte a MP3 usando ytdlp.
    Devuelve un buffer en memoria y el nombre del archivo final.
    """
    temp_dir = tempfile.mkdtemp()
    output_path = os.path.join(temp_dir, "%(title)s.%(ext)s")

    # yt-dlp descargará el mejor audio y lo convertirá a MP3 automáticamente
    ydl_opts = {
        "format": "bestaudio",
        "outtmpl": output_path,
        "quiet": True,
        "no_warnings": True,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "320",
        }],
    }

    try:
        # Descargar y convertir con yt-dlp
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(youtube_url, download=True)
            title = safe_filename(info.get("title", "audio"))

        # Buscar el archivo MP3 resultante
        mp3_file = None
        for f in os.listdir(temp_dir):
            if f.endswith(".mp3"):
                mp3_file = os.path.join(temp_dir, f)
                break

        if not mp3_file:
            raise Exception("No se encontró el archivo MP3 generado.")

        # Cargar el MP3 en memoria
        buffer = BytesIO()
        with open(mp3_file, "rb") as f:
            buffer.write(f.read())
        buffer.seek(0)

        filename = f"{title}.mp3"
        return buffer, filename

    except Exception as e:
        raise Exception(f"Error al procesar audio: {e}")

    finally:
        # Borrar archivos temporales
        try:
            for f in os.listdir(temp_dir):
                os.remove(os.path.join(temp_dir, f))
            os.rmdir(temp_dir)
        except:
            pass
