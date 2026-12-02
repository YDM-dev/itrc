from vrux.text import tokenize


def test_negation_and_html_cleanup():
    result = tokenize("<p>I didn't like the tracking!</p> https://example.com")
    assert "not" in result
    assert "tracking" in result
    assert "https" not in result


def test_non_english_or_empty_text_safe():
    assert tokenize("") == []
    assert tokenize(None) == []


def test_missing_review_values():
    import numpy as np
    import pandas as pd

    for value in (None, np.nan, pd.NA):
        assert tokenize(value) == []


def test_negation_preserves_motion_terms():
    for review in ("cannot move", "can't move", "can’t move", "couldn't move"):
        assert {"not", "move"} <= set(tokenize(review))
    assert {"not", "track"} <= set(tokenize("won't track"))
