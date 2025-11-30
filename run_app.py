import os, sys
from pathlib import Path
from dotenv import load_dotenv

# 🔥 Ensure project root is on Python path
ROOT = Path(__file__).resolve().parent
sys.path.append(str(ROOT))

# 🔥 Load environment variables from .env
load_dotenv(str(ROOT / ".env"))

from src.ui.app_streamlit import *  # no main() required, streamlit runs itself

print("Environment loaded. Use:")
print("➡ streamlit run src/ui/app_streamlit.py")
