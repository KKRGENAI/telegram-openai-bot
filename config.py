"""
=============================================================
  KKR GenAI Innovations — Telegram OpenAI Bot
  config.py  |  Loads all settings from the .env file
=============================================================

  What this file does:
  - Reads your secret keys from the .env file
  - Makes those values available to the rest of the project
  - Shows clear errors if any required key is missing

  You do NOT need to edit this file.
  All your settings live in the .env file.
=============================================================
"""

import os
from dotenv import load_dotenv

# Load values from .env into the environment
load_dotenv()

# ── Required keys ─────────────────────────────────────────────
TELEGRAM_BOT_TOKEN: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
OPENAI_API_KEY: str     = os.getenv("OPENAI_API_KEY", "")

# ── Optional / configurable keys ──────────────────────────────
OPENAI_MODEL: str   = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
MAX_HISTORY: int    = int(os.getenv("MAX_HISTORY", "10"))
BOT_PERSONALITY: str = os.getenv(
    "BOT_PERSONALITY",
    "You are a helpful AI assistant created by KKR GenAI Innovations. "
    "You help students and professionals learn about AI and technology. "
    "Be friendly, clear, and educational in your responses.",
)

# ── Validate that required keys are present ───────────────────
def validate_config() -> None:
    """Raise an error early if any required environment variable is missing."""
    missing = []
    if not TELEGRAM_BOT_TOKEN:
        missing.append("TELEGRAM_BOT_TOKEN")
    if not OPENAI_API_KEY:
        missing.append("OPENAI_API_KEY")

    if missing:
        raise EnvironmentError(
            f"\n\n  [ERROR] Missing required environment variables: {', '.join(missing)}\n"
            f"  Please copy .env.example to .env and fill in the missing values.\n"
            f"  See the README.md for detailed instructions.\n"
        )
