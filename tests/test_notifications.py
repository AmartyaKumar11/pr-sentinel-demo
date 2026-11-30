from unittest.mock import MagicMock

import pytest

import src.notifications as notifications
from src.notifications import send_email


@pytest.mark.parametrize(
    "recipient",
    ["", " ", "   ", "\t\n", "\t \n ", None],
)
def test_send_email_raises_when_recipient_blank(recipient):
    with pytest.raises(ValueError, match="recipient is required"):
        send_email(recipient, "subject", "body")


def test_send_email_succeeds_for_valid_recipient(monkeypatch):
    info = MagicMock()
    monkeypatch.setattr(notifications.logger, "info", info)

    assert send_email("user@example.com", "Hello", "Body text") is True
    info.assert_called_once_with("Sending email to user@example.com: Hello")