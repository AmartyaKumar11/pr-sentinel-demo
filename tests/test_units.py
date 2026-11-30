from src.units import to_kilometers


def test_to_kilometers_converts_one_mile():
    assert to_kilometers(1) == 1.609
