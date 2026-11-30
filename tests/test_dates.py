from src.dates import is_weekend


def test_is_weekend_is_true_for_sunday_only_among_these():
    assert is_weekend(6) is True
    assert is_weekend(0) is False
