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


def test_charge_rejects_a_missing_user_id():
    with pytest.raises(ValueError) as excinfo:
        charge("", "token", 10)
    assert str(excinfo.value) == "User id is required"


def test_charge_rejects_a_missing_token():
    with pytest.raises(ValueError) as excinfo:
        charge("user-1", "", 10)
    assert str(excinfo.value) == "Token is required"


def test_charge_defaults_currency_to_usd_and_returns_a_full_result():
    result = charge("user-1", "token", 10)
    assert result["currency"] == "USD"
    assert set(result.keys()) == {
        "transaction_id",
        "user_id",
        "amount",
        "currency",
        "status",
    }
    assert result["transaction_id"]
    assert result["user_id"] == "user-1"
    assert result["amount"] == 10
    assert result["status"] == "charged"


def test_refund_returns_a_full_result():
    result = refund("txn-456", 10)
    assert set(result.keys()) == {"transaction_id", "refund_amount", "status"}
    assert result["transaction_id"] == "txn-456"
    assert result["refund_amount"] == 10
    assert result["status"] == "refunded"


def test_refund_rejects_a_missing_transaction_id():
    with pytest.raises(ValueError) as excinfo:
        refund("", 10)
    assert str(excinfo.value) == "Transaction id is required"
