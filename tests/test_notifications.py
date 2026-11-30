import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pytest

from src.notifications import send_email


def test_send_email_empty_recipient_raises():
    with pytest.raises(ValueError, match="Recipient is required"):
        send_email("", "Subject", "Body")


def test_send_email_whitespace_recipient_raises():
    with pytest.raises(ValueError, match="Recipient is required"):
        send_email("   ", "Subject", "Body")


def test_send_email_valid_recipient_returns_true():
    assert send_email("a@example.com", "Hello", "Body") is True