import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DB_PATH = os.getenv("AXL_DB_PATH", str(DATA_DIR / "axl_chat.db"))
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
DEFAULT_MODEL = os.getenv("AXL_DEFAULT_MODEL", "llama3.2")
DEFAULT_TEMPERATURE = float(os.getenv("AXL_TEMPERATURE", "0.7"))
DEFAULT_SYSTEM_PROMPT = (
    "You are AXL, a helpful, private, offline-capable local AI assistant."
)
