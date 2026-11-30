import pytest

from src.notifications import send_email


def test_send_email_empty_recipient_raises():
    with pytest.raises(ValueError, match='Recipient is required'):
        send_email('', 'subject', 'body')


def test_send_email_valid_returns_true():
    assert send_email('user@example.com', 'subject', 'body') is True