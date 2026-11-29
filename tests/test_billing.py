import pytest

from src.billing import charge, refund


def test_charge_rejects_a_non_positive_amount():
    with pytest.raises(ValueError):
        charge("user-1", "token", 0)


def test_charge_returns_the_amount():
    result = charge("user-1", "token", 10)
    assert result["amount"] == 10


def test_refund_rejects_a_non_positive_amount():
    with pytest.raises(ValueError):
        refund("txn-456", -5)


def test_refund_rejects_a_zero_amount():
    with pytest.raises(ValueError):
        refund("txn-456", 0)


def test_refund_rejects_a_missing_transaction():
    with pytest.raises(ValueError):
        refund("", 10)


def test_refund_returns_the_amount():
    result = refund("txn-456", 10)
    assert result["status"] == "refunded"
    assert result["refund_amount"] == 10


def test_charge_rejects_an_empty_user_id():
    with pytest.raises(ValueError, match="User id is required"):
        charge("", "token", 10)


def test_charge_rejects_an_empty_token():
    with pytest.raises(ValueError, match="Token is required"):
        charge("user-1", "", 10)


def test_charge_rejects_a_negative_amount():
    with pytest.raises(ValueError, match="Amount must be positive"):
        charge("user-1", "token", -1)


def test_charge_returns_the_status():
    result = charge("user-1", "token", 10)
    assert result["status"] == "charged"