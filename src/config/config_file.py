from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
TRADES_FILE = Path(os.getenv("TRADES_FILE", DATA_DIR / "trades_with_stock_meta.json"))