import pytest

from src.pricing import round_money


@pytest.mark.parametrize(
    "value",
    [-0.01, -1, -123.456],
)
def test_round_money_negative_raises(value):
    with pytest.raises(ValueError) as excinfo:
        round_money(value)
    assert str(excinfo.value) == "value must not be negative"


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0, 0),
        (1.234, 1.23),
        (2.345, 2.35),
        (10, 10),
    ],
)
def test_round_money_non_negative(value, expected):
    assert round_money(value) == expected