from pathlib import Path
import os
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")
MODEL_DIR = ROOT / "models"
DATA_DIR = ROOT / "data"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
FEATURES = [
    "duration", "src_bytes", "dst_bytes", "packet_count",
    "failed_logins", "unique_dst_ports", "connection_rate"
]
