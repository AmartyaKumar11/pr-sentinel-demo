"""Seeded rehearsal fixture: text helpers."""


def slugify(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("text is required")
    return "-".join(text.lower().split())
