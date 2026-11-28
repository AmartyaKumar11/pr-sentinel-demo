import pytest
from src.notifications import send_email, send_sms


def test_send_email(caplog):
    with caplog.at_level("INFO", logger="src.notifications"):
        assert send_email("alice@example.com", "Subject", "Body") is True
    assert "Sending email to alice@example.com: Subject" in caplog.text


def test_send_sms(caplog):
    with caplog.at_level("INFO", logger="src.notifications"):
        assert send_sms("+15551234567", "Hello") is True
    assert "Sending SMS to +15551234567: Hello" in caplog.text