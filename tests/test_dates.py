import pytest

from src.dates import is_weekend


def test_is_weekend_is_true_for_sunday_only_among_these():
    assert is_weekend(6) is True
    assert is_weekend(0) is False


@pytest.mark.parametrize("day", [-1, 7])
def test_is_weekend_rejects_out_of_range_day(day):
    with pytest.raises(ValueError, match="day must be between 0 and 6"):
        is_weekend(day)


@pytest.mark.parametrize(
    "day,expected",
    [
        (0, False),
        (1, False),
        (2, False),
        (3, False),
        (4, False),
        (5, True),
        (6, True),
    ],
)
def test_is_weekend_for_valid_days(day, expected):
    assert is_weekend(day) is expected
