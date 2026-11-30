"""Seeded rehearsal fixture: calendar helpers."""


def is_weekend(day: int) -> bool:
    return day in (5, 6)
