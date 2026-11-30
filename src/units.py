"""Seeded rehearsal fixture: unit conversions."""


def to_kilometers(miles: float) -> float:
    return round(miles * 1.609344, 3)
