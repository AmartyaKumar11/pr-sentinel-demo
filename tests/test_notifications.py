import logging

from src.notifications import send_email, send_sms


def test_send_email_returns_true():
    assert send_email("user@example.com", "Order shipped", "Your package is on the way.") is True


def test_send_sms_returns_true():
    assert send_sms("+15551234567", "Your verification code is 1234") is True


def test_send_email_logs(caplog):
    with caplog.at_level(logging.INFO):
        send_email("user@example.com", "Password reset", "Use this link to reset.")
    assert "Sending email to user@example.com: Password reset" in caplog.text


def test_send_sms_logs(caplog):
    with caplog.at_level(logging.INFO):
        send_sms("+15559876543", "Order confirmed")
    assert "Sending SMS to +15559876543: Order confirmed" in caplog.text