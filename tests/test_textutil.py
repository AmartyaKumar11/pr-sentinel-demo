import pytest

from src.textutil import slugify


def test_slugify_joins_words_with_hyphens():
    assert slugify("Hello World") == "hello-world"


@pytest.mark.parametrize(
    "text",
    ["", "   ", "\t\n "],
)
def test_slugify_raises_for_empty_or_whitespace(text):
    with pytest.raises(ValueError, match="text is required"):
        slugify(text)


@pytest.mark.parametrize(
    "text,expected",
    [
        ("Hello World", "hello-world"),
        ("hello", "hello"),
        ("  Hello   World  ", "hello-world"),
        ("Hello\tWorld\nAgain", "hello-world-again"),
        ("HELLO WORLD", "hello-world"),
        ("a", "a"),
    ],
)
def test_slugify_returns_expected_output_for_valid_input(text, expected):
    assert slugify(text) == expected
