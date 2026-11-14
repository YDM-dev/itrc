import pandas as pd
import pytest

from vrux.io import expand_genres, load_reviews


def test_one_review_can_belong_to_two_genres(tmp_path):
    filename = tmp_path / "reviews.csv"
    pd.DataFrame([
        {"Title": "Demo", "Genre": "Action, Sports", "Rating": 4, "Review": "good"},
        {"Title": "Demo", "Genre": "Action", "Rating": 3, "Review": "not good"},
    ]).to_csv(filename, index=False)
    source = load_reviews(filename)
    result = expand_genres(source)
    assert len(source) == 2
    assert len(result) == 3
    assert result["source_row"].tolist() == [0, 0, 1]
    assert result["Genre"].tolist() == ["Action", "Sports", "Action"]


def test_unknown_review_identifiers_are_not_invented(tmp_path):
    filename = tmp_path / "reviews.csv"
    pd.DataFrame([
        {"Title": "Demo", "Genre": "Puzzle", "Rating": 5, "Review": "excellent"},
        {"Title": "Demo", "Genre": "Puzzle", "Rating": 5, "Review": "excellent"},
    ]).to_csv(filename, index=False)
    assert len(load_reviews(filename)) == 2  # Same text does not prove same user.


def test_required_schema(tmp_path):
    filename = tmp_path / "bad.csv"
    pd.DataFrame({"Title": ["Demo"]}).to_csv(filename, index=False)
    with pytest.raises(ValueError, match="Missing required columns"):
        load_reviews(filename)
