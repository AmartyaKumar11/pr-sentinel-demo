"""Seeded rehearsal fixture: unit conversions."""


def to_kilometers(miles: float) -> float:
    if miles < 0:
        raise ValueError("miles must not be negative")
    return round(miles * 1.609344, 3)
