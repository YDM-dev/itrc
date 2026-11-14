import pandas as pd

from vrux.baseline import top_terms
from vrux.io import expand_genres


def test_baseline_counts_multi_label_review_once_per_genre():
    source = pd.DataFrame([
        {"source_row": 0, "Title": "Game", "Genre": "Action, Sports", "Rating": 5, "Review": "fast fun"},
    ])
    output = top_terms(source, expand_genres(source), [["fast", "fun"]])
    assert set(output["genre"]) == {"Action", "Sports"}
    assert len(output[(output.genre == "Sports") & (output.term == "fast")]) == 1
