from src.textutil import slugify


def test_slugify_joins_words_with_hyphens():
    assert slugify("Hello World") == "hello-world"
