"""Main client for the INEGI Indicadores API 2.0."""

import time
from functools import lru_cache
from typing import Iterable, Optional, Union

import pandas as pd
import requests

from .config import (
    BASE_URL,
    DEFAULT_API_VERSION,
    DEFAULT_LANGUAGE,
    DEFAULT_MOST_RECENT,
    DEFAULT_REGION,
    DEFAULT_TIMEOUT,
    get_token,
)
from .exceptions import (
    AuthenticationError,
    INEGIConnectionError,
    INEGIError,
    RateLimitError,
    ServerError,
)
from .indicators import Indicator

RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}

# INEGI's FREQ metadata field for quarterly series. Its TIME_PERIOD strings
# encode the quarter number (1-4) in the month slot (e.g. "2010/02" = Q2), so
# parsing them as literal calendar months would put all four quarters inside
# Jan-Apr. Detected via FREQ so it applies to any quarterly indicator, not
# just the ones this catalog currently ships.
QUARTERLY_FREQ_CODE = "4"


class INEGIClient:
    """Client for fetching indicator time series from the INEGI API 2.0.

    Args:
        token: API token. Defaults to the INEGI_API_TOKEN env var.
        timeout: Per-request timeout in seconds.
        max_retries: Max retry attempts for transient errors (429/5xx/network),
            using exponential backoff (backoff_factor * 2**attempt seconds).
        backoff_factor: Base delay in seconds for the retry backoff.
        cache_size: Max number of distinct URLs to cache responses for.
            Set to 0 to disable caching. Each fetched (indicator, area) pair
            maps to one URL, so this bounds how many distinct queries are
            remembered before evicting the least-recently-used one.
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

    def _build_url(self, code: str, bank: str, area: str = DEFAULT_REGION) -> str:
        return (
            f"{BASE_URL}/INDICATOR/{code}/{DEFAULT_LANGUAGE}/{area}/"
            f"{DEFAULT_MOST_RECENT}/{bank}/{DEFAULT_API_VERSION}/{self.token}?type=json"
        )

    def _fetch(self, url: str) -> dict:
        """GETs a URL with exponential-backoff retries on transient failures.

        Retries on: network errors, timeouts, HTTP 429, and HTTP 5xx.
        Does NOT retry on 401/403 (bad token) or 400 (bad request, e.g. an
        unknown indicator code) - those won't succeed on a second try.
        """
        last_exc: Optional[Exception] = None

        for attempt in range(self.max_retries + 1):
            try:
                response = requests.get(url, timeout=self.timeout)
            except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as exc:
                last_exc = INEGIConnectionError(str(exc))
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
                    raise RateLimitError("Rate limited by INEGI API after exhausting retries")
                raise ServerError(f"INEGI API server error (HTTP {response.status_code}) after exhausting retries")

            if response.status_code >= 400:
                raise INEGIError(f"INEGI API error (HTTP {response.status_code}): {response.text[:200]}")

            try:
                return response.json()
            except ValueError as exc:
                raise INEGIError("INEGI API returned a non-JSON response (malformed request?)") from exc

        # Unreachable, but keeps type-checkers happy.
        raise last_exc or INEGIError("Request failed for an unknown reason")

    def get_indicator(self, indicator: Union[str, Indicator], bank: Optional[str] = None, area: str = DEFAULT_REGION) -> pd.DataFrame:
        """Fetches a single indicator's full time series.

        Args:
            indicator: Either an Indicator from inegi_client.indicators, or a
                raw indicator code string (in which case `bank` is required).
            bank: "BISE" or "BIE-BISE". Required when `indicator` is a plain
                code string; inferred when it's an Indicator.
            area: Geographic area code ("00" = national).

        Returns:
            DataFrame indexed by date with a single "valor" column.
        """
        if isinstance(indicator, Indicator):
            code, bank = indicator.code, indicator.bank
        else:
            code = indicator
            if bank is None:
                raise ValueError("bank is required when passing a raw indicator code string")

        url = self._build_url(code, bank, area)
        data = self._fetch_cached(url)

        series = data["Series"][0]
        observations = series["OBSERVATIONS"]
        freq = series.get("FREQ")

        if freq == QUARTERLY_FREQ_CODE:
            fechas = []
            for obs in observations:
                year, quarter = obs["TIME_PERIOD"].split("/")
                month = (int(quarter) - 1) * 3 + 1
                fechas.append(f"{year}-{month:02d}-01")
            fecha_col = pd.to_datetime(fechas)
        else:
            fecha_col = pd.to_datetime(
                [obs["TIME_PERIOD"] for obs in observations], format="mixed"
            )

        df = pd.DataFrame(
            {
                "fecha": fecha_col,
                "valor": [
                    float(obs["OBS_VALUE"]) if obs["OBS_VALUE"] not in (None, "") else float("nan")
                    for obs in observations
                ],
            }
        )
        df = df.sort_values("fecha").set_index("fecha")
        return df[::-1].sort_index()

    def get_indicators(self, indicators: Iterable[Union[str, Indicator]], bank: Optional[str] = None, area: str = DEFAULT_REGION) -> pd.DataFrame:
        """Fetches multiple indicators and joins them into one wide DataFrame.

        Args:
            indicators: Indicator objects or raw code strings (see get_indicator).
            bank: Required only if any item in `indicators` is a raw code string.
            area: Geographic area code ("00" = national).

        Returns:
            DataFrame indexed by date, one column per indicator (named after
            Indicator.name, or the raw code string).
        """
        columns = {}
        for indicator in indicators:
            name = indicator.name if isinstance(indicator, Indicator) else indicator
            columns[name] = self.get_indicator(indicator, bank=bank, area=area)["valor"]

        return pd.DataFrame(columns)

    def cache_info(self):
        """Returns the lru_cache hit/miss stats, or None if caching is disabled."""
        return self._fetch_cached.cache_info() if hasattr(self._fetch_cached, "cache_info") else None

    def clear_cache(self) -> None:
        """Clears all cached responses."""
        if hasattr(self._fetch_cached, "cache_clear"):
            self._fetch_cached.cache_clear()
