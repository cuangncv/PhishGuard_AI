import os
from dotenv import load_dotenv

load_dotenv(override=True)

# Application Config
GEMINI_MODEL = "gemini-3.1-flash-lite"
URGENCY_THRESHOLD = 80
TYPOSQUATTING_THRESHOLD = 0.75
