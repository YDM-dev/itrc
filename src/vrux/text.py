"""Deterministic text cleanup. Negation is retained for qualitative analysis."""

from __future__ import annotations

import html
import re
from collections.abc import Iterable

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

NEGATIONS = {"no", "not", "never", "nor", "without"}
STOPWORDS = set(ENGLISH_STOP_WORDS) - NEGATIONS
TOKEN_RE = re.compile(r"[a-z]+")
URL_RE = re.compile(r"https?://\S+|www\.\S+", re.IGNORECASE)
TAG_RE = re.compile(r"<[^>]+>")
CONTRACTION_RE = re.compile(r"\b([a-z]+)n['’]t\b")


def tokenize(text: object, *, lemmatize: bool = False) -> list[str]:
    value = html.unescape(str(text or "")).lower()
    value = URL_RE.sub(" ", value)
    value = TAG_RE.sub(" ", value)
    value = CONTRACTION_RE.sub(r"\1 not", value)
    words = [word for word in TOKEN_RE.findall(value) if len(word) >= 3 or word in NEGATIONS]
    words = [word for word in words if word not in STOPWORDS]
    if lemmatize:
        try:
            from nltk.stem import WordNetLemmatizer

            stem = WordNetLemmatizer()
            words = [stem.lemmatize(word) for word in words]
        except LookupError as exc:
            raise RuntimeError(
                "WordNet is unavailable. Run: python -m nltk.downloader wordnet"
            ) from exc
    return words


def tokenize_many(reviews: Iterable[str], *, lemmatize: bool = False) -> list[list[str]]:
    return [tokenize(review, lemmatize=lemmatize) for review in reviews]
