"""Seeded rehearsal fixture: money helpers."""


def round_money(value: float) -> float:
    if value < 0:
        raise ValueError("value must not be negative")
    return round(value, 2)
