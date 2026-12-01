import pytest

from src.units import to_kilometers


def test_to_kilometers_converts_one_mile():
    assert to_kilometers(1) == 1.609


def test_to_kilometers_rejects_negative_miles():
    with pytest.raises(ValueError, match="miles must not be negative"):
        to_kilometers(-1)


def test_to_kilometers_non_negative_unchanged():
    assert to_kilometers(0) == 0.0
    assert to_kilometers(1) == 1.609
    assert to_kilometers(2.5) == round(2.5 * 1.609344, 3)
