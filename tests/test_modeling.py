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


def test_topic_selection_and_override():
    from vrux.modeling import model_topics

    docs = [["motion", "tracking", "controls", "movement"] for _ in range(12)]
    docs += [["music", "rhythm", "beat", "song"] for _ in range(12)]
    cfg = {"lda": {"topic_min": 2, "topic_max": 3, "passes": 2,
                   "min_documents": 12, "min_word_count": 1, "top_n": 4}}
    metrics, topics, overview = model_topics({0: docs}, cfg, 42)
    row = overview.iloc[0]
    assert metrics.selected.sum() == 1
    assert row.selected_coherence_cv == metrics.coherence_cv.max()
    cfg["lda"]["fixed_topics"] = {0: 3}
    metrics, topics, overview = model_topics({0: docs}, cfg, 42)
    assert len(topics) == 3
    assert overview.iloc[0].selection == "fixed_topics"
    assert metrics.loc[metrics.selected, "topics"].tolist() == [3]
    assert np.isfinite(overview.iloc[0].selected_heldout_perplexity)


def test_invalid_topic_override():
    import pytest
    from vrux.modeling import model_topics

    with pytest.raises(ValueError, match="Unknown cluster IDs"):
        model_topics({}, {"lda": {"fixed_topics": {2: 3}}}, 42)
