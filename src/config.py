# src/config.py
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("❌ GEMINI_API_KEY not found in .env file")

# UPDATED FOR MARCH 2026 - Gemini 1.5 models are shut down
MODEL_NAME = "gemini-2.5-flash"          # ← This is the current stable fast model

# Pricing (updated March 2026 rates for gemini-2.5-flash)
INPUT_PRICE_PER_M = 0.075   # USD per million input tokens
OUTPUT_PRICE_PER_M = 0.30   # USD per million output tokens

CHUNK_SIZE = 600
CHUNK_OVERLAP = 100
TOP_K = 8