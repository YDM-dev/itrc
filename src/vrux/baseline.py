"""Deliberately simple baseline: raw token/bigram frequency by genre."""

from __future__ import annotations

from collections import Counter, defaultdict

import pandas as pd


def top_terms(
    source: pd.DataFrame, expanded: pd.DataFrame, tokens: list[list[str]], top_n: int = 15
) -> pd.DataFrame:
    if len(tokens) != len(source):
        raise ValueError("Tokens must correspond to one row of the source dataset each")

    by_genre: dict[str, Counter[str]] = defaultdict(Counter)
    # Each source review can legitimately belong to several genres.
    for genre, source_row in expanded[["Genre", "source_row"]].itertuples(index=False):
        terms = tokens[int(source_row)]
        by_genre[str(genre)].update(terms)
        by_genre[str(genre)].update(" ".join(pair) for pair in zip(terms, terms[1:]))

    rows = [
        {"genre": genre, "rank": rank, "term": term, "frequency": count}
        for genre, frequencies in sorted(by_genre.items())
        for rank, (term, count) in enumerate(frequencies.most_common(top_n), start=1)
    ]
    return pd.DataFrame(rows, columns=["genre", "rank", "term", "frequency"])
