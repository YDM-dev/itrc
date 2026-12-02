"""Diagnostic figures generated from actual results (never illustrative curves)."""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def genre_distribution(counts: pd.DataFrame, destination: Path, limit: int = 15) -> None:
    shown = counts.head(limit).iloc[::-1]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.barh(shown["Genre"], shown["expanded_rows"])
    ax.set(xlabel="Genre-expanded rows", title="Genres by normalized review count")
    fig.tight_layout()
    fig.savefig(destination, dpi=150)
    plt.close(fig)


def silhouette_curve(scores: pd.DataFrame, selected_k: int, destination: Path) -> None:
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(scores["k"], scores["silhouette"], marker="o")
    ax.axvline(selected_k, linestyle="--", label=f"selected k={selected_k}")
    ax.set(xlabel="Number of genre clusters (K)", ylabel="Silhouette score")
    ax.legend()
    fig.tight_layout()
    fig.savefig(destination, dpi=150)
    plt.close(fig)


def lda_diagnostics(metrics: pd.DataFrame, output_dir: Path) -> None:
    if metrics.empty:
        return
    for cluster_id, subset in metrics.groupby("cluster_id", sort=True):
        fig, left = plt.subplots(figsize=(8, 4.5))
        left.plot(subset["topics"], subset["coherence_cv"], marker="o", label="coherence c_v")
        left.set(xlabel="Topic count", ylabel="Coherence (higher generally better)")
        right = left.twinx()
        right.plot(
            subset["topics"], subset["heldout_perplexity"],
            marker="s", linestyle="--", label="held-out perplexity",
        )
        right.set_ylabel("Held-out perplexity (lower generally better)")
        selected = subset.loc[subset["selected"], "topics"]
        if not selected.empty:
            left.axvline(selected.iloc[0], color="gray", linestyle=":", label=f"selected={selected.iloc[0]}")
        handles, labels = left.get_legend_handles_labels()
        other_handles, other_labels = right.get_legend_handles_labels()
        left.legend(handles + other_handles, labels + other_labels, loc="best", fontsize=8)
        left.set_title(f"Topic selection diagnostics: cluster {cluster_id}")
        fig.tight_layout()
        fig.savefig(output_dir / f"lda_cluster_{cluster_id}.png", dpi=150)
        plt.close(fig)
