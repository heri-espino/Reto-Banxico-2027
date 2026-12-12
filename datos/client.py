"""Main client for Banxico's SIE API v1."""

import time
from functools import lru_cache
from typing import Iterable, Optional, Union

import pandas as pd
import requests

from .config import BASE_URL, DEFAULT_TIMEOUT, get_token
from .exceptions import (
    AuthenticationError,
    BanxicoConnectionError,
    BanxicoError,
    RateLimitError,
    ServerError,
)
from .series import Serie

RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}


class BanxicoClient:
    """Client for fetching time series from Banxico's SIE API v1.

    Args:
        token: API token. Defaults to the BANXICO_API_TOKEN env var (banxico.env).
        timeout: Per-request timeout in seconds.
        max_retries: Max retry attempts for transient errors (429/5xx/network),
            using exponential backoff (backoff_factor * 2**attempt seconds).
        backoff_factor: Base delay in seconds for the retry backoff.
        cache_size: Max number of distinct URLs to cache responses for.
            Set to 0 to disable caching.
    """

    def __init__(
        self,
        token: Optional[str] = None,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = 3,
        backoff_factor: float = 1.0,
        cache_size: int = 128,
    ):
        self.token = token or get_token()
        self.timeout = timeout
        self.max_retries = max_retries
        self.backoff_factor = backoff_factor
        self._fetch_cached = lru_cache(maxsize=cache_size)(self._fetch) if cache_size else self._fetch

    def _build_url(self, code: str, fecha_inicio: Optional[str], fecha_fin: Optional[str]) -> str:
        if fecha_inicio and fecha_fin:
            return f"{BASE_URL}/{code}/datos/{fecha_inicio}/{fecha_fin}"
        return f"{BASE_URL}/{code}/datos"

    def _fetch(self, url: str) -> dict:
        """GETs a URL with exponential-backoff retries on transient failures.

        Retries on: network errors, timeouts, HTTP 429, and HTTP 5xx.
        Does NOT retry on 401/403 (bad token) or 400 (bad request, e.g. an
        unknown series code) - those won't succeed on a second try.
        """
        headers = {"Bmx-Token": self.token, "Accept": "application/json"}
        last_exc: Optional[Exception] = None

        for attempt in range(self.max_retries + 1):
            try:
                response = requests.get(url, headers=headers, timeout=self.timeout)
            except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as exc:
                last_exc = BanxicoConnectionError(str(exc))
                if attempt < self.max_retries:
                    time.sleep(self.backoff_factor * (2**attempt))
                    continue
                raise last_exc from exc

            if response.status_code in (401, 403):
                raise AuthenticationError(f"Invalid or expired API token (HTTP {response.status_code})")

            if response.status_code in RETRYABLE_STATUS_CODES:
                if attempt < self.max_retries:
                    time.sleep(self.backoff_factor * (2**attempt))
                    continue
                if response.status_code == 429:
                    raise RateLimitError("Rate limited by Banxico API after exhausting retries")
                raise ServerError(f"Banxico API server error (HTTP {response.status_code}) after exhausting retries")

            if response.status_code >= 400:
                raise BanxicoError(f"Banxico API error (HTTP {response.status_code}): {response.text[:200]}")

            try:
                return response.json()
            except ValueError as exc:
                raise BanxicoError("Banxico API returned a non-JSON response (malformed request?)") from exc

        raise last_exc or BanxicoError("Request failed for an unknown reason")

    def get_serie(self, serie: Union[str, Serie], fecha_inicio: Optional[str] = None, fecha_fin: Optional[str] = None) -> pd.DataFrame:
        """Fetches a single series' time series.

        Args:
            serie: Either a Serie from banxico_client.series, or a raw series
                code string (e.g. "SF61745").
            fecha_inicio: Optional start date "YYYY-MM-DD" to limit the query
                server-side (both fecha_inicio and fecha_fin must be given together).
            fecha_fin: Optional end date "YYYY-MM-DD".

        Returns:
            DataFrame indexed by date with a single "valor" column.
        """
        code = serie.code if isinstance(serie, Serie) else serie
        url = self._build_url(code, fecha_inicio, fecha_fin)
        data = self._fetch_cached(url)

        datos = data["bmx"]["series"][0]["datos"]

        df = pd.DataFrame(
            {
                "fecha": [d["fecha"] for d in datos],
                "valor": [
                    float(d["dato"]) if d["dato"] not in (None, "", "N/E") else float("nan")
                    for d in datos
                ],
            }
        )
        df["fecha"] = pd.to_datetime(df["fecha"], format="%d/%m/%Y")
        return df.set_index("fecha").sort_index()

    def get_series(self, series: Iterable[Union[str, Serie]], fecha_inicio: Optional[str] = None, fecha_fin: Optional[str] = None) -> pd.DataFrame:
        """Fetches multiple series and joins them into one wide DataFrame.

        Returns:
            DataFrame indexed by date, one column per series (named after
            Serie.name, or the raw code string).
        """
        columns = {}
        for serie in series:
            name = serie.name if isinstance(serie, Serie) else serie
            columns[name] = self.get_serie(serie, fecha_inicio=fecha_inicio, fecha_fin=fecha_fin)["valor"]

        return pd.DataFrame(columns)

    def cache_info(self):
        """Returns the lru_cache hit/miss stats, or None if caching is disabled."""
        return self._fetch_cached.cache_info() if hasattr(self._fetch_cached, "cache_info") else None

    def clear_cache(self) -> None:
        """Clears all cached responses."""
        if hasattr(self._fetch_cached, "cache_clear"):
            self._fetch_cached.cache_clear()
