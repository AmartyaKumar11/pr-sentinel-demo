from unittest.mock import patch

import pytest

from src.notifications import send_email


def test_send_email_empty_recipient_raises():
    with pytest.raises(ValueError, match="recipient is required"):
        send_email(to="", subject="Hi", body="Hello")


def test_send_email_whitespace_only_recipient_raises():
    with pytest.raises(ValueError, match="recipient is required"):
        send_email(to="   ", subject="Hi", body="Hello")


@patch("src.notifications.logger")
def test_send_email_valid_recipient(mock_logger):
    result = send_email(to="user@example.com", subject="Hi", body="Hello")

    assert result is True
    mock_logger.info.assert_called_once_with(
        "Sending email to user@example.com: Hi"
    )