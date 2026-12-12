"""Connection health checks for Banxico's SIE API v1."""

import time
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

import requests

from .config import BASE_URL, DEFAULT_TIMEOUT, get_token

# Tasa objetivo - stable, always-populated daily series used as a lightweight
# probe to verify connectivity/token validity. Verified live against the API.
PING_SERIES = "SF61745"


@dataclass
class ConnectionStatus:
    """Result of a single connectivity check against the Banxico API."""

    is_connected: bool
    status_code: Optional[int]
    latency_ms: Optional[float]
    checked_at: datetime
    message: str

    def __bool__(self) -> bool:
        return self.is_connected


def check_connection(token: Optional[str] = None, timeout: float = DEFAULT_TIMEOUT) -> ConnectionStatus:
    """Pings Banxico's SIE API with a lightweight, always-populated series.

    Args:
        token: API token to test. Defaults to the BANXICO_API_TOKEN env var.
        timeout: Request timeout in seconds.

    Returns:
        A ConnectionStatus describing the outcome.
    """
    token = token or get_token()
    url = f"{BASE_URL}/{PING_SERIES}/datos/oportuno"
    headers = {"Bmx-Token": token, "Accept": "application/json"}

    started = time.monotonic()
    try:
        response = requests.get(url, headers=headers, timeout=timeout)
    except requests.exceptions.Timeout:
        return ConnectionStatus(
            is_connected=False, status_code=None, latency_ms=None,
            checked_at=datetime.now(), message=f"Connection timed out after {timeout}s",
        )
    except requests.exceptions.ConnectionError as exc:
        return ConnectionStatus(
            is_connected=False, status_code=None, latency_ms=None,
            checked_at=datetime.now(), message=f"Network error: {exc}",
        )

    latency_ms = (time.monotonic() - started) * 1000
    checked_at = datetime.now()

    if response.status_code == 200:
        try:
            payload = response.json()
        except ValueError:
            payload = None

        if isinstance(payload, dict) and "bmx" in payload:
            return ConnectionStatus(
                is_connected=True, status_code=200, latency_ms=latency_ms,
                checked_at=checked_at, message="Connected",
            )

        return ConnectionStatus(
            is_connected=False, status_code=200, latency_ms=latency_ms,
            checked_at=checked_at, message="Unexpected response body (not valid Banxico JSON)",
        )

    if response.status_code in (401, 403):
        message = "Invalid or expired API token"
    elif response.status_code == 429:
        message = "Rate limited by Banxico API"
    elif response.status_code >= 500:
        message = "Banxico API server error"
    else:
        message = f"Unexpected status code: {response.status_code}"

    return ConnectionStatus(
        is_connected=False, status_code=response.status_code, latency_ms=latency_ms,
        checked_at=checked_at, message=message,
    )
