"""Seeded rehearsal fixture: calendar helpers."""


def is_weekend(day: int) -> bool:
    if day < 0 or day > 6:
        raise ValueError("day must be between 0 and 6")
    return day in (5, 6)
