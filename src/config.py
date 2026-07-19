import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

EMBEDDING_MODEL = "all-MiniLM-L6-v2"

CHROMA_DB_DIR = "chroma_db"

DATA_DIR = "data"

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")