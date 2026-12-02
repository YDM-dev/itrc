"""Deterministic text cleanup. Negation is retained for qualitative analysis."""

from __future__ import annotations

import html
import re
from collections.abc import Iterable

import pandas as pd
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

NEGATIONS = {"no", "not", "never", "nor", "without"}
UX_TERMS = {"move", "moving", "motion", "control", "controls", "tracking"}
STOPWORDS = set(ENGLISH_STOP_WORDS) - NEGATIONS - UX_TERMS
TOKEN_RE = re.compile(r"[a-z]+")
URL_RE = re.compile(r"https?://\S+|www\.\S+", re.IGNORECASE)
TAG_RE = re.compile(r"<[^>]+>")
CONTRACTION_RE = re.compile(r"\b([a-z]+)n['’]t\b")


def tokenize(text: object, *, lemmatize: bool = False) -> list[str]:
    if text is None or pd.isna(text):
        return []
    value = html.unescape(str(text)).lower()
    value = URL_RE.sub(" ", value)
    value = TAG_RE.sub(" ", value)
    value = re.sub(r"\b(?:cannot|can['’]t)\b", "can not", value)
    value = re.sub(r"\bwon['’]t\b", "will not", value)
    value = re.sub(r"\bshan['’]t\b", "shall not", value)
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
