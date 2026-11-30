from src.admin import dashboard
import base64
import json
import time


def _make_valid_token(user_id="userid123", exp_offset=3600):
    """Helper to create a valid token with proper exp claim."""
    payload = {"exp": time.time() + exp_offset}
    payload_json = json.dumps(payload)
    payload_b64 = base64.urlsafe_b64encode(payload_json.encode()).decode().rstrip("=")
    return f"header.{payload_b64}.signature"


def test_dashboard_returns_stats_with_valid_token():
    """Test that dashboard returns expected stats with valid admin token."""
    token = _make_valid_token()
    result = dashboard(token)
    
    assert result["total_users"] == 1000
    assert result["total_orders"] == 5000
    assert result["revenue"] == 250000.00


def test_dashboard_rejects_invalid_token():
    """Test that dashboard raises ValueError for invalid token."""
    try:
        dashboard("")
        assert False, "Expected ValueError for invalid token"
    except ValueError:
        pass


def test_dashboard_rejects_expired_token():
    """Test that dashboard raises ValueError for expired token."""
    expired_token = _make_valid_token(exp_offset=-3600)
    
    try:
        dashboard(expired_token)
        assert False, "Expected ValueError for expired token"
    except ValueError:
        pass
