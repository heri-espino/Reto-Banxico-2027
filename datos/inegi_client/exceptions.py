"""Custom exception hierarchy for the INEGI Indicadores API 2.0 client."""


class INEGIError(Exception):
    """Base exception for all errors raised by this client."""


class AuthenticationError(INEGIError):
    """Raised when the API rejects the token (HTTP 401/403)."""


class RateLimitError(INEGIError):
    """Raised when the API throttles the client (HTTP 429)."""


class ServerError(INEGIError):
    """Raised when the API fails on its end (HTTP 5xx)."""


class INEGIConnectionError(INEGIError):
    """Raised when the client cannot reach the API (timeout, DNS, network)."""


def raise_for_status_code(status_code: int, detail: str = "") -> None:
    """Raises the exception matching an INEGI API HTTP status code.

    Args:
        status_code: HTTP status code returned by the API.
        detail: Extra context (e.g. response body excerpt) for the message.

    No-op for 2xx status codes.
    """
    if 200 <= status_code < 300:
        return
    suffix = f": {detail}" if detail else ""
    if status_code in (401, 403):
        raise AuthenticationError(f"Invalid or expired API token (HTTP {status_code}){suffix}")
    if status_code == 429:
        raise RateLimitError(f"Rate limited by INEGI API (HTTP 429){suffix}")
    if status_code >= 500:
        raise ServerError(f"INEGI API server error (HTTP {status_code}){suffix}")
    raise INEGIError(f"Unexpected HTTP status {status_code}{suffix}")
