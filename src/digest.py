"""Seeded rehearsal fixture: daily digest mail. Deliberately untested."""

from src.notifications import send_email


def send_digest(to: str, lines: list) -> bool:
    return send_email(to, "Daily digest", "\n".join(lines))
