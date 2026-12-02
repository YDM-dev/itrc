"""Genre-level feature reconstruction and exploratory topic modeling.

The publication does not document its exact K-means encoding. Consequently this
is an explicitly labeled *reconstruction*, rather than original author code.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Mapping
from typing import Any

import numpy as np
import pandas as pd
from gensim import corpora
from gensim.models import CoherenceModel, LdaModel, Word2Vec
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfTransformer
from sklearn.metrics import silhouette_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import normalize


def train_word2vec(
    tokens: list[list[str]], settings: Mapping[str, Any], seed: int
) -> Word2Vec:
    documents = [words for words in tokens if words]
    if not documents:
        raise ValueError("No text remains after preprocessing")
    cfg = settings["word2vec"]
    return Word2Vec(
        sentences=documents,
        vector_size=int(cfg["vector_size"]),
        window=int(cfg["window"]),
        min_count=int(cfg["min_count"]),
        sg=int(cfg["sg"]),
        workers=1,
        epochs=int(cfg["epochs"]),
        seed=seed,
    )


def document_vectors(tokens: list[list[str]], model: Word2Vec) -> np.ndarray:
    dim = model.vector_size
    vectors = np.zeros((len(tokens), dim), dtype=np.float32)
    for idx, words in enumerate(tokens):
        included = [model.wv[word] for word in words if word in model.wv]
        if included:
            vectors[idx] = np.mean(included, axis=0)
    return vectors


def genre_features(
    expanded: pd.DataFrame,
    document_embeddings: np.ndarray,
    *,
    embedding_weight: float = 0.75,
    title_weight: float = 0.25,
) -> tuple[list[str], np.ndarray]:
    """Combine title co-occurrence and review-language evidence per *genre*.

    To avoid a popular game's many reviews overwhelming the genre representation,
    average review embeddings within (genre, title), then average titles within genre.
    This equal-title weighting is an explicit reconstruction decision.
    """
    if min(embedding_weight, title_weight) < 0 or embedding_weight + title_weight <= 0:
        raise ValueError("Feature weights must be nonnegative and not both zero")
    if int(expanded["source_row"].max()) >= len(document_embeddings):
        raise ValueError("Review embeddings and source rows do not align")

    # Source row -> language embedding; pandas aggregation avoids building a huge 3D array.
    content = expanded[["Genre", "Title", "source_row"]].copy()
    content["review_vector"] = [document_embeddings[int(i)] for i in content["source_row"]]
    title_means = (
        content.groupby(["Genre", "Title"], sort=True)["review_vector"]
        .agg(lambda values: np.mean(np.stack(values.to_list()), axis=0))
        .reset_index()
    )
    genre_means = (
        title_means.groupby("Genre", sort=True)["review_vector"]
        .agg(lambda values: np.mean(np.stack(values.to_list()), axis=0))
        .reset_index()
    )
    genres = genre_means["Genre"].tolist()
    semantic = normalize(np.stack(genre_means["review_vector"].to_list()))

    # Sparse title incidence (one row per fine-grained genre, one column per game).
    incidence = pd.crosstab(content["Genre"], content["Title"]).gt(0).astype(float)
    incidence = incidence.reindex(genres)
    title_matrix = TfidfTransformer().fit_transform(incidence.to_numpy()).toarray()
    title_matrix = normalize(title_matrix)
    features = np.concatenate(
        [semantic * embedding_weight, title_matrix * title_weight], axis=1
    )
    return genres, features


def choose_genre_clusters(
    genres: list[str], features: np.ndarray, settings: Mapping[str, Any], seed: int
) -> tuple[pd.DataFrame, pd.DataFrame, int]:
    """Tune K on the number of *genres*, not the number of review rows."""
    cfg = settings["clustering"]
    count = len(genres)
    if count < 4:
        raise ValueError("Need at least four fine-grained genres for a meaningful K sweep")
    start = max(2, int(cfg["k_min"]))
    end = min(int(cfg["k_max"]), count - 1)
    if end < start:
        raise ValueError("No valid K values for this number of genres")

    rows = []
    for k in range(start, end + 1):
        labels = KMeans(n_clusters=k, random_state=seed, n_init=15).fit_predict(features)
        if len(np.unique(labels)) < 2:
            continue
        rows.append({"k": k, "silhouette": float(silhouette_score(features, labels))})
    if not rows:
        raise ValueError("No nondegenerate K-means solutions were found")
    scores = pd.DataFrame(rows).sort_values("k").reset_index(drop=True)
    forced = cfg.get("fixed_k")
    best_k = int(forced) if forced is not None else int(
        scores.loc[scores["silhouette"].idxmax(), "k"]
    )
    if best_k not in set(scores["k"]):
        raise ValueError(f"fixed_k={best_k} is outside the valid sweep")

    fitted = KMeans(n_clusters=best_k, random_state=seed, n_init=15).fit(features)
    mapping = pd.DataFrame({"genre": genres, "cluster_id": fitted.labels_.astype(int)})
    return mapping.sort_values(["cluster_id", "genre"]), scores, best_k


def cluster_documents(
    expanded: pd.DataFrame, mapping: pd.DataFrame, tokenized: list[list[str]]
) -> dict[int, list[list[str]]]:
    """A review appears at most once per representative cluster.

    It may appear in *different* clusters if it was tagged with different genres;
    those are multi-label memberships, not new independent user reviews.
    """
    joined = expanded[["Genre", "source_row"]].merge(
        mapping, left_on="Genre", right_on="genre", validate="many_to_one"
    )
    joined = joined.drop_duplicates(["cluster_id", "source_row"])
    output: dict[int, list[list[str]]] = defaultdict(list)
    for cluster_id, source_row in joined[["cluster_id", "source_row"]].itertuples(index=False):
        words = tokenized[int(source_row)]
        if len(words) > 1:
            output[int(cluster_id)].append(words)
    return dict(output)


def model_topics(
    grouped_docs: Mapping[int, list[list[str]]], settings: Mapping[str, Any], seed: int
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Fit per-cluster LDA; select a candidate by coherence, report perplexity.

    These are exploratory diagnostics, not a validation of topic ground truth.
    For any publication, examine top words and representative documents manually.
    """
    cfg = settings["lda"]
    overrides = {int(key): int(value) for key, value in (cfg.get("fixed_topics") or {}).items()}
    unknown = set(overrides) - set(grouped_docs)
    if unknown:
        raise ValueError(f"Unknown cluster IDs in fixed_topics: {sorted(unknown)}")
    metrics: list[dict[str, Any]] = []
    topics: list[dict[str, Any]] = []
    cluster_info: list[dict[str, Any]] = []

    for cluster, original in sorted(grouped_docs.items()):
        documents = [doc for doc in original if len(doc) > 1]
        sample_limit = cfg.get("max_documents")
        if sample_limit is not None and len(documents) > int(sample_limit):
            rng = np.random.default_rng(seed + cluster)
            idx = np.sort(rng.choice(len(documents), size=int(sample_limit), replace=False))
            documents = [documents[int(i)] for i in idx]

        if len(documents) < int(cfg["min_documents"]):
            cluster_info.append({"cluster_id": cluster, "status": "too_few_documents", "n_docs": len(documents)})
            continue
        train, test = train_test_split(documents, test_size=0.2, random_state=seed)
        dictionary = corpora.Dictionary(train)
        dictionary.filter_extremes(no_below=int(cfg["min_word_count"]), no_above=0.90)
        if len(dictionary) < 5:
            cluster_info.append({"cluster_id": cluster, "status": "too_small_vocabulary", "n_docs": len(documents)})
            continue

        train_corpus = [bow for doc in train if (bow := dictionary.doc2bow(doc))]
        test_corpus = [dictionary.doc2bow(doc) for doc in test]
        if not train_corpus or not any(test_corpus):
            cluster_info.append({"cluster_id": cluster, "status": "empty_holdout_corpus", "n_docs": len(documents)})
            continue

        candidates = []
        for n in range(int(cfg["topic_min"]), int(cfg["topic_max"]) + 1):
            if n >= len(dictionary):
                continue
            model = LdaModel(
                corpus=train_corpus,
                id2word=dictionary,
                num_topics=n,
                passes=int(cfg["passes"]),
                random_state=seed,
                eval_every=None,
            )
            coherence = CoherenceModel(
                model=model, texts=train, dictionary=dictionary, coherence="c_v", processes=1
            ).get_coherence()
            bound = model.log_perplexity(test_corpus)
            # gensim's log_perplexity is a per-word bound. This proxy depends on
            # dictionary and split; compare only candidates within the same group.
            perplexity = float(2.0 ** (-bound))
            metrics.append({
                "cluster_id": cluster,
                "topics": n,
                "coherence_cv": float(coherence),
                "heldout_perplexity": perplexity,
                "n_documents": len(documents),
                "selected": False,
            })
            if np.isfinite(coherence) and np.isfinite(perplexity):
                candidates.append((float(coherence), n, model, perplexity))
        if cluster in overrides and overrides[cluster] not in {item[1] for item in candidates}:
            raise ValueError(f"fixed_topics[{cluster}]={overrides[cluster]} is not a valid candidate")
        if not candidates:
            cluster_info.append({"cluster_id": cluster, "status": "no_candidate_topics", "n_docs": len(documents)})
            continue

        if cluster in overrides:
            coherence, n_topics, best, perplexity = next(
                item for item in candidates if item[1] == overrides[cluster]
            )
            selection = "fixed_topics"
        else:
            coherence, n_topics, best, perplexity = max(candidates, key=lambda item: (item[0], -item[1]))
            selection = "max_coherence"
        for row in metrics:
            if row["cluster_id"] == cluster:
                row["selected"] = row["topics"] == n_topics
        cluster_info.append({
            "cluster_id": cluster,
            "status": "ok",
            "n_docs": len(documents),
            "selected_topics": n_topics,
            "selected_coherence_cv": float(coherence),
            "selected_heldout_perplexity": perplexity,
            "selection": selection,
        })
        for topic_id in range(n_topics):
            words = best.show_topic(topic_id, topn=int(cfg["top_n"]))
            topics.append({
                "cluster_id": cluster,
                "topic_id": topic_id,
                "topic_words": " | ".join(f"{token}:{weight:.3f}" for token, weight in words),
            })

    selected_clusters = {row["cluster_id"] for row in cluster_info if row["status"] == "ok"}
    if set(overrides) - selected_clusters:
        raise ValueError("A fixed_topics cluster could not be modeled")

    return (
        pd.DataFrame(metrics, columns=["cluster_id", "topics", "coherence_cv", "heldout_perplexity", "n_documents", "selected"]),
        pd.DataFrame(topics, columns=["cluster_id", "topic_id", "topic_words"]),
        pd.DataFrame(cluster_info, columns=["cluster_id", "status", "n_docs", "selected_topics", "selected_coherence_cv", "selected_heldout_perplexity", "selection"]),
    )
