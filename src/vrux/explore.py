"""Small, transparent EDA tables; no model required."""

from __future__ import annotations

import pandas as pd


def profile(source: pd.DataFrame, expanded: pd.DataFrame) -> dict[str, int | float]:
    review_lengths = source["Review"].str.split().map(len)
    return {
        "source_reviews": int(len(source)),
        "genre_expanded_rows": int(len(expanded)),
        "unique_titles": int(source.loc[source["Title"].ne(""), "Title"].nunique()),
        "fine_grained_genres": int(expanded["Genre"].nunique()),
        "empty_reviews": int(source["Review"].str.strip().eq("").sum()),
        "missing_ratings": int(source["Rating"].isna().sum()),
        "median_words_per_review": float(review_lengths.median()),
        "max_genres_per_source_row": int(expanded.groupby("source_row").size().max()),
    }


def genre_counts(expanded: pd.DataFrame) -> pd.DataFrame:
    return (
        expanded.groupby("Genre", dropna=False)
        .agg(expanded_rows=("source_row", "size"), titles=("Title", "nunique"))
        .sort_values("expanded_rows", ascending=False)
        .reset_index()
    )


def ratings_by_genre(expanded: pd.DataFrame) -> pd.DataFrame:
    return (
        expanded.groupby("Genre", dropna=False)["Rating"]
        .agg(["count", "mean", "median"])
        .round(3)
        .reset_index()
    )
