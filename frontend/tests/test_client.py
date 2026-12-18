import pytest

from api.client import StudyCompanionClient
from api.errors import ApiResponseError, BackendUnavailable, InvalidResponse
from api.schemas import ConnectionState


def make_client(url, **kwargs):
    return StudyCompanionClient(url, timeout=2, health_timeout=2, **kwargs)


# ---------------------------------------------------------------- connection check


def test_connected_when_health_returns_200(http_server):
    http_server.routes["/health"] = (200, {"status": "ok"})
    status = make_client(http_server.url).check_connection()
    assert status.state is ConnectionState.CONNECTED
    assert status.http_status == 200


def test_unhealthy_when_server_runs_but_health_route_is_missing(http_server):
    # No route registered -> the test server answers 404, like a backend without /health.
    status = make_client(http_server.url).check_connection()
    assert status.state is ConnectionState.UNHEALTHY
    assert status.http_status == 404
    assert "/health" in status.detail


def test_unreachable_when_nothing_is_listening(closed_port_url):
    status = make_client(closed_port_url).check_connection()
    assert status.state is ConnectionState.UNREACHABLE
    assert status.http_status is None


def test_custom_health_path(http_server):
    http_server.routes["/api/ping"] = (200, {})
    status = make_client(http_server.url, health_path="api/ping").check_connection()
    assert status.state is ConnectionState.CONNECTED


def test_check_connection_never_raises(closed_port_url):
    make_client(closed_port_url).check_connection()  # must not raise


# --------------------------------------------------------------------- transport


def test_request_json_returns_decoded_body(http_server):
    http_server.routes["/thing"] = (200, {"value": 42})
    assert make_client(http_server.url).request_json("GET", "/thing") == {"value": 42}


def test_request_json_raises_with_fastapi_detail(http_server):
    http_server.routes["/boom"] = (422, {"detail": "question is required"})
    with pytest.raises(ApiResponseError) as info:
        make_client(http_server.url).request_json("GET", "/boom")
    assert info.value.status_code == 422
    assert info.value.detail == "question is required"


def test_request_json_raises_on_non_json_success(http_server):
    http_server.routes["/html"] = (200, b"<html>not json</html>")
    with pytest.raises(InvalidResponse):
        make_client(http_server.url).request_json("GET", "/html")


def test_request_json_raises_backend_unavailable(closed_port_url):
    with pytest.raises(BackendUnavailable):
        make_client(closed_port_url).request_json("GET", "/anything")


def test_base_url_and_path_join_cleanly(http_server):
    http_server.routes["/thing"] = (200, {"ok": True})
    client = make_client(http_server.url + "/")
    assert client.request_json("GET", "thing") == {"ok": True}


def test_client_sends_no_credentials(http_server):
    http_server.routes["/health"] = (200, {})
    make_client(http_server.url).check_connection()
    sent = http_server.seen_headers[0]
    assert "authorization" not in sent
    assert not any("key" in name for name in sent)
