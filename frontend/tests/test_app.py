"""Smoke tests: run the real app script in Streamlit's headless test harness."""

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

APP_PATH = str(Path(__file__).resolve().parents[1] / "app.py")


def run_app(monkeypatch, base_url: str) -> AppTest:
    monkeypatch.setenv("ASTU_API_BASE_URL", base_url)
    monkeypatch.setenv("ASTU_HEALTH_TIMEOUT", "2")
    return AppTest.from_file(APP_PATH, default_timeout=30).run()


def all_markdown(at: AppTest) -> str:
    parts = [m.value for m in at.markdown]
    parts += [m.value for m in at.sidebar.markdown]
    parts += [c.value for c in at.caption]
    parts += [c.value for c in at.sidebar.caption]
    return "\n".join(parts)


def test_app_starts_without_errors_when_backend_is_down(monkeypatch, closed_port_url):
    at = run_app(monkeypatch, closed_port_url)
    assert not at.exception
    text = all_markdown(at)
    assert "ASTU AI Study Companion" in text
    assert "Not connected" in text


def test_dashboard_shows_connected_when_backend_is_healthy(monkeypatch, http_server):
    http_server.routes["/health"] = (200, {"status": "ok"})
    at = run_app(monkeypatch, http_server.url)
    assert not at.exception
    assert "Connected" in all_markdown(at)


def test_dashboard_marks_tools_as_not_built(monkeypatch, closed_port_url):
    at = run_app(monkeypatch, closed_port_url)
    text = all_markdown(at)
    for tool in ("AI Chat", "Quiz Generator", "Study Planner", "Document Library"):
        assert tool in text
    assert text.count("Not built yet") >= 4


def test_invalid_config_shows_error_instead_of_crashing(monkeypatch):
    at = run_app(monkeypatch, "localhost:8000")  # missing http://
    assert not at.exception
    assert any("Configuration problem" in e.value for e in at.error)


def test_connection_button_exists_in_sidebar(monkeypatch, closed_port_url):
    at = run_app(monkeypatch, closed_port_url)
    labels = [b.label for b in at.sidebar.button]
    assert "Check connection" in labels


def test_check_connection_button_rechecks_backend(monkeypatch, http_server):
    http_server.routes["/health"] = (200, {})
    at = run_app(monkeypatch, http_server.url)
    assert "Connected" in all_markdown(at)

    http_server.routes.clear()  # backend "loses" its health route
    button = next(b for b in at.sidebar.button if b.label == "Check connection")
    at = button.click().run()
    assert not at.exception
    assert "Reachable, not healthy" in all_markdown(at)
