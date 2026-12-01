import pytest

from src.invoices import bill_user, bill_late_fee


def test_bill_user_returns_correct_structure():
    result = bill_user("user-123", 100.0)
    assert result["user_id"] == "user-123"
    assert result["amount"] == 100.0


def test_bill_user_rounds_amount():
    result = bill_user("user-456", 123.456)
    assert result["user_id"] == "user-456"
    assert result["amount"] == 123.46


def test_bill_user_raises_on_negative_amount():
    with pytest.raises(ValueError) as excinfo:
        bill_user("user-789", -10.0)
    assert str(excinfo.value) == "value must not be negative"


def test_bill_late_fee_returns_correct_structure():
    result = bill_late_fee("user-123", 100.0)
    assert result["user_id"] == "user-123"
    assert result["amount"] == 110.0


def test_bill_late_fee_rounds_amount():
    result = bill_late_fee("user-456", 100.123)
    assert result["user_id"] == "user-456"
    assert result["amount"] == 110.14


def test_bill_late_fee_raises_on_negative_amount():
    with pytest.raises(ValueError) as excinfo:
        bill_late_fee("user-789", -10.0)
    assert str(excinfo.value) == "value must not be negative"


def test_bill_user_raises_on_empty_user_id():
    with pytest.raises(ValueError, match="user_id is required"):
        bill_user("", 10.0)


def test_bill_user_raises_on_whitespace_user_id():
    for bad_id in ("   ", "\t\n"):
        with pytest.raises(ValueError, match="user_id is required"):
            bill_user(bad_id, 10.0)


def test_bill_user_valid_call_unchanged():
    assert bill_user("user-123", 42.567) == {"user_id": "user-123", "amount": 42.57}
