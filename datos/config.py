"""Configuration and constants for Banxico's SIE API v1."""

import os
from pathlib import Path

from dotenv import load_dotenv

# Banxico's token lives in its own banxico.env (separate from INEGI_API_TOKEN's .env).
load_dotenv(Path(__file__).resolve().parent.parent.parent / "banxico.env")

BASE_URL = "https://www.banxico.org.mx/SieAPIRest/service/v1/series"

DEFAULT_TIMEOUT = 15  # seconds


def get_token() -> str:
    """Reads the Banxico API token from the BANXICO_API_TOKEN environment variable.

    Raises:
        RuntimeError: if the token is not set.
    """
    token = os.getenv("BANXICO_API_TOKEN")
    if not token:
        raise RuntimeError(
            "BANXICO_API_TOKEN is not set. Add it to banxico.env "
            "(get a free token at https://www.banxico.org.mx/SieAPIRest/service/v1/token)."
        )
    return token
