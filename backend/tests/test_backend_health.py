"""Backend API tests for M&A Precision Mechanical Inc.

Since this is a static-landing-page site, backend must be minimal:
- GET /api/         -> 200
- GET /api/health   -> 200 {status: ok}
- POST /api/booking -> 404/405 (no booking endpoints should exist)
"""
import pytest
import requests

BASE_URL = "http://localhost:8001"


@pytest.fixture(scope="module")
def api_client():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json"})
    return s


class TestHealthEndpoints:
    def test_health_ok(self, api_client):
        r = api_client.get(f"{BASE_URL}/api/health", timeout=10)
        assert r.status_code == 200
        body = r.json()
        assert body == {"status": "ok"}

    def test_root_ok(self, api_client):
        r = api_client.get(f"{BASE_URL}/api/", timeout=10)
        assert r.status_code == 200
        body = r.json()
        assert "message" in body
        assert "M&A" in body["message"]


class TestNoBookingEndpoints:
    """Confirm booking endpoints do NOT exist (user requested no booking flow)."""

    def test_post_booking_not_found(self, api_client):
        r = api_client.post(f"{BASE_URL}/api/booking", json={}, timeout=10)
        assert r.status_code in (404, 405)

    def test_post_bookings_not_found(self, api_client):
        r = api_client.post(f"{BASE_URL}/api/bookings", json={}, timeout=10)
        assert r.status_code in (404, 405)

    def test_get_bookings_not_found(self, api_client):
        r = api_client.get(f"{BASE_URL}/api/bookings", timeout=10)
        assert r.status_code in (404, 405)
