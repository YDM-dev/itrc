"""CLI: run a baseline before assuming a complex model is useful."""

from __future__ import annotations

import argparse
import hashlib
import json
import logging
import platform
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path

import numpy as np
import yaml

from vrux.baseline import top_terms
from vrux.explore import genre_counts, profile, ratings_by_genre
from vrux.io import expand_genres, load_reviews
from vrux.plots import genre_distribution, silhouette_curve, lda_diagnostics
from vrux.text import tokenize_many

LOGGER = logging.getLogger("vrux")
DEFAULT_CONFIG = Path(__file__).resolve().parents[2] / "configs" / "default.yaml"


def write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def read_config(path: Path) -> dict:
    with path.open(encoding="utf-8") as stream:
        config = yaml.safe_load(stream)
    if not isinstance(config, dict):
        raise ValueError("Config must be a YAML mapping")
    return config


def sha256(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["eda", "baseline", "model"])
    parser.add_argument("--input", type=Path, required=True, help="CSV with Title,Genre,Rating,Review")
    parser.add_argument("--output", type=Path, default=Path("reports/study"))
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args(argv)

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s | %(message)s",
    )
    logging.getLogger("gensim").setLevel(logging.WARNING)
    config = read_config(args.config)
    np.random.seed(int(config["seed"]))
    args.output.mkdir(parents=True, exist_ok=True)

    source = load_reviews(args.input)
    expanded = expand_genres(source)
    if expanded.empty:
        raise ValueError("No genre labels available after normalization")
    stats = profile(source, expanded)
    write_json(args.output / "profile.json", stats)
    counts = genre_counts(expanded)
    counts.to_csv(args.output / "genre_counts.csv", index=False)
    figures = args.output / "figures"
    figures.mkdir(exist_ok=True)
    genre_distribution(counts, figures / "genre_distribution.png")
    ratings_by_genre(expanded).to_csv(args.output / "ratings_by_genre.csv", index=False)
    LOGGER.info("Input: %s source reviews -> %s genre-expanded rows", len(source), len(expanded))

    if args.command in {"baseline", "model"}:
        LOGGER.info("Tokenizing English review text")
        tokens = tokenize_many(source["Review"], lemmatize=bool(config["lemmatize"]))
        baseline = top_terms(source, expanded, tokens)
        baseline.to_csv(args.output / "top_terms_baseline.csv", index=False)
        LOGGER.info("Baseline exported for %d fine-grained genres", expanded["Genre"].nunique())

    if args.command == "model":
        from vrux.modeling import (
            choose_genre_clusters,
            cluster_documents,
            document_vectors,
            genre_features,
            model_topics,
            train_word2vec,
        )

        LOGGER.info("Training corpus Word2Vec (1 worker for stability)")
        model = train_word2vec(tokens, config, seed=int(config["seed"]))
        vectors = document_vectors(tokens, model)
        cfg = config["clustering"]
        genres, features = genre_features(
            expanded, vectors,
            embedding_weight=float(cfg["embedding_weight"]),
            title_weight=float(cfg["title_weight"]),
        )
        labels, scores, k = choose_genre_clusters(genres, features, config, int(config["seed"]))
        labels.to_csv(args.output / "genre_clusters.csv", index=False)
        scores.to_csv(args.output / "silhouette.csv", index=False)
        silhouette_curve(scores, k, figures / "silhouette.png")
        LOGGER.info("Grouped %d fine-grained genres into %d clusters", len(genres), k)

        grouped = cluster_documents(expanded, labels, tokens)
        LOGGER.info("Fitting per-cluster LDA (can be slow on large datasets)")
        metrics, topics, overview = model_topics(grouped, config, int(config["seed"]))
        metrics.to_csv(args.output / "lda_metrics.csv", index=False)
        topics.to_csv(args.output / "topics.csv", index=False)
        overview.to_csv(args.output / "cluster_topic_overview.csv", index=False)
        lda_diagnostics(metrics, figures)

    settings = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "command": args.command,
        "input_sha256": sha256(args.input),
        "data_profile": stats,
        "settings": config,
        "implementation": "Exploratory reconstruction; original code unavailable",
        "python": platform.python_version(),
        "versions": {
            package: metadata.version(package)
            for package in ["pandas", "numpy", "scikit-learn", "gensim", "nltk"]
        },
    }
    write_json(args.output / "run_metadata.json", settings)
    LOGGER.info("Saved artifacts to %s", args.output.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
