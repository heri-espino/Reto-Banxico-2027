"""Banxico SIE API v1 client."""

from .exceptions import (
    BanxicoError,
    AuthenticationError,
    RateLimitError,
    ServerError,
    BanxicoConnectionError,
)
from .status import ConnectionStatus, check_connection
from .client import BanxicoClient
from .series import CATALOG, TASA_OBJETIVO, TIIE, INPC_NO_SUBYACENTE

__all__ = [
    "BanxicoError",
    "AuthenticationError",
    "RateLimitError",
    "ServerError",
    "BanxicoConnectionError",
    "ConnectionStatus",
    "check_connection",
    "BanxicoClient",
    "CATALOG",
    "TASA_OBJETIVO",
    "TIIE",
    "INPC_NO_SUBYACENTE",
]

__version__ = "0.1.0"
