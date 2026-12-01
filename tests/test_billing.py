import pytest

from src.billing import charge, refund


def test_charge_rejects_a_non_positive_amount():
    with pytest.raises(ValueError):
        charge("user-1", "token", 0)


def test_charge_returns_the_amount():
    result = charge("user-1", "token", 10)
    assert result["amount"] == 10


def test_charge_defaults_currency_to_usd_and_returns_full_shape():
    result = charge("user-1", "token", 10)
    assert result["currency"] == "USD"
    assert result["status"] == "charged"
    assert result["user_id"] == "user-1"
    assert result["amount"] == 10
    assert result["transaction_id"]
    assert set(result.keys()) == {"transaction_id", "user_id", "amount", "currency", "status"}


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


def test_refund_returns_full_shape():
    result = refund("txn-456", 10)
    assert result["transaction_id"] == "txn-456"
    assert result["refund_amount"] == 10
    assert result["status"] == "refunded"
    assert set(result.keys()) >= {"transaction_id", "refund_amount", "status"}


def test_refund_rejects_an_empty_transaction_id():
    with pytest.raises(ValueError, match="Transaction id is required"):
        refund("", 10)


def test_charge_rejects_an_empty_user_id():
    with pytest.raises(ValueError, match="User id is required"):
        charge("", "token", 10)


def test_charge_rejects_an_empty_token():
    with pytest.raises(ValueError, match="Token is required"):
        charge("user-1", "", 10)


def test_charge_returns_the_status():
    result = charge("user-1", "token", 10)
    assert result["status"] == "charged"


def test_refund_rejects_amount_above_limit():
    with pytest.raises(ValueError, match="Amount must not exceed 10000"):
        refund("txn-456", 10001)


def test_refund_allows_amount_at_limit():
    result = refund("txn-456", 10000)
    assert result == {
        "transaction_id": "txn-456",
        "refund_amount": 10000,
        "status": "refunded",
    }


def test_refund_valid_small_amount_unchanged():
    result = refund("txn-456", 10)
    assert result == {
        "transaction_id": "txn-456",
        "refund_amount": 10,
        "status": "refunded",
    }
