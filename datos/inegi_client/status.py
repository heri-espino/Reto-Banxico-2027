"""Connection health checks for the INEGI Indicadores API 2.0."""

import time
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

import requests

from .config import (
    BASE_URL,
    DEFAULT_API_VERSION,
    DEFAULT_BANK,
    DEFAULT_LANGUAGE,
    DEFAULT_MOST_RECENT,
    DEFAULT_REGION,
    DEFAULT_TIMEOUT,
    PING_INDICATOR,
    get_token,
)
from .exceptions import raise_for_status_code


@dataclass
class ConnectionStatus:
    """Result of a single connectivity check against the INEGI API."""

    is_connected: bool
    status_code: Optional[int]
    latency_ms: Optional[float]
    checked_at: datetime
    message: str

    def __bool__(self) -> bool:
        return self.is_connected

    def raise_if_error(self) -> None:
        """Raises the matching INEGIError subclass if the check failed.

        Does nothing if the connection succeeded.
        """
        if self.is_connected:
            return
        if self.status_code is not None:
            raise_for_status_code(self.status_code, detail=self.message)
        from .exceptions import INEGIConnectionError

        raise INEGIConnectionError(self.message)


def check_connection(token: Optional[str] = None, timeout: float = DEFAULT_TIMEOUT) -> ConnectionStatus:
    """Pings the INEGI API with a lightweight, always-populated indicator.

    Used to verify network reachability and token validity before running
    real queries, without raising exceptions (inspect the returned
    ConnectionStatus, or call .raise_if_error() to convert it into one).

    Args:
        token: API token to test. Defaults to the INEGI_API_TOKEN env var.
        timeout: Request timeout in seconds.

    Returns:
        A ConnectionStatus describing the outcome.
    """
    token = token or get_token()
    url = (
        f"{BASE_URL}/INDICATOR/{PING_INDICATOR}/{DEFAULT_LANGUAGE}/{DEFAULT_REGION}/"
        f"{DEFAULT_MOST_RECENT}/{DEFAULT_BANK}/{DEFAULT_API_VERSION}/{token}?type=json"
    )

    started = time.monotonic()
    try:
        response = requests.get(url, timeout=timeout)
    except requests.exceptions.Timeout:
        return ConnectionStatus(
            is_connected=False,
            status_code=None,
            latency_ms=None,
            checked_at=datetime.now(),
            message=f"Connection timed out after {timeout}s",
        )
    except requests.exceptions.ConnectionError as exc:
        return ConnectionStatus(
            is_connected=False,
            status_code=None,
            latency_ms=None,
            checked_at=datetime.now(),
            message=f"Network error: {exc}",
        )

    latency_ms = (time.monotonic() - started) * 1000
    checked_at = datetime.now()

    if response.status_code == 200:
        # INEGI's edge occasionally serves an HTML "not found" page with a
        # 200 status for malformed requests, so a 200 alone isn't proof the
        # API actually answered - confirm the body is the expected JSON shape.
        try:
            payload = response.json()
        except ValueError:
            payload = None

        if isinstance(payload, dict) and "Series" in payload:
            return ConnectionStatus(
                is_connected=True,
                status_code=200,
                latency_ms=latency_ms,
                checked_at=checked_at,
                message="Connected",
            )

        return ConnectionStatus(
            is_connected=False,
            status_code=200,
            latency_ms=latency_ms,
            checked_at=checked_at,
            message="Unexpected response body (not valid indicator JSON)",
        )

    if response.status_code in (401, 403):
        message = "Invalid or expired API token"
    elif response.status_code == 429:
        message = "Rate limited by INEGI API"
    elif response.status_code >= 500:
        message = "INEGI API server error"
    else:
        message = f"Unexpected status code: {response.status_code}"

    return ConnectionStatus(
        is_connected=False,
        status_code=response.status_code,
        latency_ms=latency_ms,
        checked_at=checked_at,
        message=message,
    )
