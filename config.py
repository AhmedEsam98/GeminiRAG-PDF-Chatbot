import os
from dotenv import load_dotenv

load_dotenv()

# --- PATHS ---
SOURCE_DIRECTORY = "docs"
PERSIST_DIRECTORY = "db"

# --- EMBEDDING SETTINGS ---
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"

# --- LLM SETTINGS ---
HF_TOKEN = os.getenv("HF_TOKEN")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found. Please add it to your .env file.")

# --- SPLITTING SETTINGS ---
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50