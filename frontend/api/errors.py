"""Exceptions raised by the API client. Views catch these and show error states."""

from __future__ import annotations


class ApiError(Exception):
    """Base class for every error the API client raises."""


class BackendUnavailable(ApiError):
    """The backend could not be reached (not running, wrong URL, or timed out)."""


class ApiResponseError(ApiError):
    """The backend answered with an HTTP error status (4xx / 5xx)."""

    def __init__(self, status_code: int, detail: str) -> None:
        super().__init__(f"HTTP {status_code}: {detail}")
        self.status_code = status_code
        self.detail = detail


class InvalidResponse(ApiError):
    """The backend answered successfully but the body was not valid JSON."""
