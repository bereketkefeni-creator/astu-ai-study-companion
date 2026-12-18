"""HTTP client for the FastAPI backend.

This module is the ONLY place in the frontend that talks to the backend. It does
not import Streamlit, so it can be tested on its own.

Milestone 1 provides:
  * the transport layer (`request`, `request_json`) with clean error mapping, and
  * `check_connection()` for the sidebar status badge.

Feature endpoints (chat, quiz, planner, documents) are NOT here yet. Each one will
be added in its own milestone, after reading the matching backend source, so the
request and response shapes come from the real code rather than assumptions.
"""

from __future__ import annotations

import time
from typing import Any, Optional

import requests

from api.errors import ApiError, ApiResponseError, BackendUnavailable, InvalidResponse
from api.schemas import ConnectionState, ConnectionStatus

_MAX_DETAIL_CHARS = 300


class StudyCompanionClient:
    def __init__(
        self,
        base_url: str,
        *,
        timeout: float = 60.0,
        health_timeout: float = 3.0,
        health_path: str = "/health",
        session: Optional[requests.Session] = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.health_timeout = health_timeout
        self.health_path = health_path if health_path.startswith("/") else f"/{health_path}"
        # No Authorization header or API key is ever added here: the frontend holds no secrets.
        self._session = session or requests.Session()

    # ------------------------------------------------------------------ transport

    def _url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def request(
        self, method: str, path: str, *, timeout: Optional[float] = None, **kwargs: Any
    ) -> requests.Response:
        """Send a request. Raises BackendUnavailable if the server cannot be reached.

        HTTP error statuses are NOT raised here; use `request_json` for that.
        """
        try:
            return self._session.request(
                method, self._url(path), timeout=timeout or self.timeout, **kwargs
            )
        except (requests.ConnectionError, requests.Timeout) as exc:
            raise BackendUnavailable(
                f"Could not reach the backend at {self.base_url} ({type(exc).__name__})."
            ) from exc
        except requests.RequestException as exc:
            raise ApiError(f"Request to {self._url(path)} failed: {exc}") from exc

    def request_json(
        self, method: str, path: str, *, timeout: Optional[float] = None, **kwargs: Any
    ) -> Any:
        """Send a request and return the decoded JSON body.

        Raises BackendUnavailable, ApiResponseError (HTTP >= 400) or InvalidResponse.
        """
        response = self.request(method, path, timeout=timeout, **kwargs)
        if response.status_code >= 400:
            raise ApiResponseError(response.status_code, self._error_detail(response))
        try:
            return response.json()
        except ValueError as exc:
            raise InvalidResponse(
                f"{method} {path} returned a non-JSON body (HTTP {response.status_code})."
            ) from exc

    @staticmethod
    def _error_detail(response: requests.Response) -> str:
        """FastAPI reports errors as {"detail": ...}; fall back to the raw text."""
        try:
            body = response.json()
        except ValueError:
            body = None
        if isinstance(body, dict) and "detail" in body:
            detail = body["detail"]
            text = detail if isinstance(detail, str) else str(detail)
        else:
            text = response.text or response.reason or "No details provided."
        return text[:_MAX_DETAIL_CHARS]

    # ------------------------------------------------------------ connection check

    def check_connection(self) -> ConnectionStatus:
        """Quick health check for the sidebar badge. Never raises.

        TODO(API): `GET <health_path>` (default /health) is an assumption of this
        frontend, not something read from your backend. If the backend uses another
        route, set ASTU_HEALTH_PATH. Until the route exists the badge reports
        "Reachable, not healthy" (the server answers, the health route does not).
        """
        now = time.time()
        try:
            response = self.request("GET", self.health_path, timeout=self.health_timeout)
        except BackendUnavailable as exc:
            return ConnectionStatus(ConnectionState.UNREACHABLE, str(exc), now)
        except ApiError as exc:
            return ConnectionStatus(ConnectionState.UNREACHABLE, str(exc), now)

        if response.ok:
            return ConnectionStatus(
                ConnectionState.CONNECTED,
                f"Backend responded on {self.health_path} (HTTP {response.status_code}).",
                now,
                response.status_code,
            )
        return ConnectionStatus(
            ConnectionState.UNHEALTHY,
            f"Server is running but {self.health_path} returned HTTP {response.status_code}.",
            now,
            response.status_code,
        )
        # ------------------------------------------------------------ study features

    def ask_question(self, question: str) -> dict:
        return self.request_json(
            "POST",
            "/ask",
            json={"question": question}
        )

    def generate_quiz(
        self,
        topic: str,
        num_questions: int = 5
    ) -> dict:
        return self.request_json(
            "POST",
            "/quiz",
            json={
                "topic": topic,
                "num_questions": num_questions
            }
        )

    def generate_study_plan(
        self,
        topic: str,
        available_hours: float
    ) -> dict:
        return self.request_json(
            "POST",
            "/plan",
            json={
                "topic": topic,
                "available_hours": available_hours
            }
        )

    def prepare_for_exam(
        self,
        topic: str,
        available_hours: float,
        num_questions: int = 5
    ) -> dict:
        return self.request_json(
            "POST",
            "/prepare",
            json={
                "topic": topic,
                "available_hours": available_hours,
                "num_questions": num_questions
            }
        )
    # ----------------------------------------------------- feature endpoints (later)
    #
    # TODO(API): added one milestone at a time, after reading the backend source:
    #   - chat      -> wraps the StudyAgent question-answering path
    #   - quiz      -> wraps the StudyAgent quiz generation path
    #   - planner   -> wraps the StudyAgent study-plan generation path
    #   - documents -> upload + listing, only once real backend ingestion exists
    # Each method will use `request_json` and return a dataclass from api/schemas.py.
