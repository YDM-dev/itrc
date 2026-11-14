import numpy as np
import pandas as pd

from vrux.io import expand_genres
from vrux.modeling import choose_genre_clusters, cluster_documents


def test_grouping_is_on_genre_count_not_reviews():
    genres = [f"genre{i}" for i in range(8)]
    rng = np.random.default_rng(42)
    features = rng.normal(size=(8, 5))
    config = {"clustering": {"k_min": 2, "k_max": 4, "fixed_k": 3}}
    mapping, scores, k = choose_genre_clusters(genres, features, config, 42)
    assert k == 3
    assert len(mapping) == 8
    assert mapping.cluster_id.nunique() == 3
    assert set(scores.k) == {2, 3, 4}


def test_one_review_is_not_double_counted_within_same_cluster():
    raw = pd.DataFrame([
        {"source_row": 0, "Title": "Demo", "Genre": "Action, Sports", "Rating": 4, "Review": "great controls"},
        {"source_row": 1, "Title": "Demo", "Genre": "Puzzle", "Rating": 4, "Review": "fun puzzle"},
    ])
    expanded = expand_genres(raw)
    mapping = pd.DataFrame({"genre": ["Action", "Sports", "Puzzle"], "cluster_id": [1, 1, 2]})
    grouped = cluster_documents(expanded, mapping, [["great", "controls"], ["fun", "puzzle"]])
    assert len(grouped[1]) == 1
    assert len(grouped[2]) == 1
