"""Custom exception hierarchy for Banxico's SIE API v1."""


class BanxicoError(Exception):
    """Base exception for all errors raised by this client."""


class AuthenticationError(BanxicoError):
    """Raised when the API rejects the token (HTTP 401/403)."""


class RateLimitError(BanxicoError):
    """Raised when the API throttles the client (HTTP 429)."""


class ServerError(BanxicoError):
    """Raised when the API fails on its end (HTTP 5xx)."""


class BanxicoConnectionError(BanxicoError):
    """Raised when the client cannot reach the API (timeout, DNS, network)."""


def raise_for_status_code(status_code: int, detail: str = "") -> None:
    """Raises the exception matching a Banxico API HTTP status code.

    No-op for 2xx status codes.
    """
    if 200 <= status_code < 300:
        return
    suffix = f": {detail}" if detail else ""
    if status_code in (401, 403):
        raise AuthenticationError(f"Invalid or expired API token (HTTP {status_code}){suffix}")
    if status_code == 429:
        raise RateLimitError(f"Rate limited by Banxico API (HTTP 429){suffix}")
    if status_code >= 500:
        raise ServerError(f"Banxico API server error (HTTP {status_code}){suffix}")
    raise BanxicoError(f"Unexpected HTTP status {status_code}{suffix}")
