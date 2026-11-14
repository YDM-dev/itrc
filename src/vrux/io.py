"""Input boundaries and row-level lineage for multi-label genres."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = ("Title", "Genre", "Rating", "Review")


def load_reviews(path: str | Path) -> pd.DataFrame:
    """Read the published four-column schema without guessing missing data."""
    frame = pd.read_csv(path, dtype={"Title": "string", "Genre": "string", "Review": "string"})
    missing = sorted(set(REQUIRED_COLUMNS) - set(frame.columns))
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")
    if frame.empty:
        raise ValueError("The input CSV is empty")

    frame = frame.copy()
    frame["source_row"] = range(len(frame))
    frame["Rating"] = pd.to_numeric(frame["Rating"], errors="coerce")
    frame["Title"] = frame["Title"].fillna("").str.strip()
    frame["Genre"] = frame["Genre"].fillna("").str.strip()
    frame["Review"] = frame["Review"].fillna("")
    return frame


def split_genres(value: object) -> list[str]:
    """The paper's examples separate genre labels with commas."""
    if pd.isna(value) or not str(value).strip():
        return []
    return list(dict.fromkeys(s.strip() for s in str(value).split(",") if s.strip()))


def expand_genres(source: pd.DataFrame) -> pd.DataFrame:
    """Turn a multi-label genre cell into genre-level rows with source lineage.

    The expanded dataset is intentionally *not* independent review samples.
    No deduplication is attempted in the absence of a trusted review ID.
    """
    expanded = source.copy()
    expanded["Genre"] = expanded["Genre"].map(split_genres)
    expanded = expanded.explode("Genre").dropna(subset=["Genre"])
    return expanded.loc[:, ["source_row", "Genre", "Title", "Rating", "Review"]].reset_index(
        drop=True
    )
