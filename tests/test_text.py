from vrux.text import tokenize


def test_negation_and_html_cleanup():
    result = tokenize("<p>I didn't like the tracking!</p> https://example.com")
    assert "not" in result
    assert "tracking" in result
    assert "https" not in result


def test_non_english_or_empty_text_safe():
    assert tokenize("") == []
    assert tokenize(None) == []
