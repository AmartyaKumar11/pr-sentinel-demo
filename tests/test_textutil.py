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
