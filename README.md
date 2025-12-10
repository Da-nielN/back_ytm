crear entorno virtual 
python -m venv venv


activar entorno virtual 
venv\Scripts\activate

instalar dependencias 
pip install -r requirements.txt

iniciar servidor
uvicorn app.main:app --reload


usar yt-dlp que es mas robusto 