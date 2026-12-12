"""Configuration and constants for the INEGI Indicadores API 2.0 client."""

import os

from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://www.inegi.org.mx/app/api/indicadores/desarrolladores/jsonxml"

DEFAULT_LANGUAGE = "es"
DEFAULT_BANK = "BISE"  # Banco de Indicadores (not "BIE-BISE" - that combined form 404s)
DEFAULT_API_VERSION = "2.0"
DEFAULT_REGION = "00"  # 00 = Nacional
DEFAULT_MOST_RECENT = "false"  # DatoMasReciente path segment required by the INDICATOR method

# Poblacion total (national, annual) - stable, always-populated series used as
# a lightweight probe to verify connectivity/token validity. Verified live
# against the API; do not swap for an indicator code that hasn't been
# confirmed the same way (INEGI's numeric codes cannot be guessed reliably).
PING_INDICATOR = "1002000001"

DEFAULT_TIMEOUT = 15  # seconds


def get_token() -> str:
    """Reads the INEGI API token from the INEGI_API_TOKEN environment variable.

    Raises:
        RuntimeError: if the token is not set.
    """
    token = os.getenv("INEGI_API_TOKEN")
    if not token:
        raise RuntimeError(
            "INEGI_API_TOKEN is not set. Create a .env file (see .env.example) "
            "or export the variable in your shell."
        )
    return token
