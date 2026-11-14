"""Generate artificial VR-style reviews solely for pipeline smoke tests."""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

GENRE_TEXT = {
    "Action": "combat moves intense fast game enjoyable level action",
    "Shooting": "aim weapon target accurate shooting tracking gun",
    "Sports": "training exercise movement workout sports fitness",
    "Puzzle": "logic clue solution clever puzzle mystery",
    "Strategy": "tactics decisions management simulation planning",
    "Music": "rhythm track beat song timing music",
    "Horror": "scary dark frightening room atmosphere horror",
    "Adventure": "explore world quests story adventure",
    "Simulation": "realistic cockpit simulation controls practice",
    "Education": "learning lesson discovery teaching educational",
    "Racing": "driving car speed circuit control racing",
    "Fitness": "sweat workout active body movement fitness",
}
GENRES = list(GENRE_TEXT)
OPTIONS = [
    "great experience but motion tracking needs polish",
    "feels immersive and intuitive when the controls respond",
    "enjoy the content but not enough activities",
    "the learning curve is steep and the settings are confusing",
    "good mechanics and solid replay value",
]


def generate(n_titles: int, reviews_per_title: int, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    records = []
    for game_idx in range(n_titles):
        primary = GENRES[game_idx % len(GENRES)]
        secondary = GENRES[(game_idx * 5 + 3) % len(GENRES)]
        labels = primary if secondary == primary else f"{primary}, {secondary}"
        for _ in range(reviews_per_title):
            records.append({
                "Title": f"Synthetic VR Title {game_idx + 1:03d}",
                "Genre": labels,
                "Rating": int(rng.integers(1, 6)),
                "Review": f"{GENRE_TEXT[primary]} {rng.choice(OPTIONS)}",
            })
    return pd.DataFrame.from_records(records)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--titles", type=int, default=36)
    parser.add_argument("--reviews-per-title", type=int, default=8)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    data = generate(args.titles, args.reviews_per_title, args.seed)
    data.to_csv(args.output, index=False)
    print(f"Wrote {len(data)} synthetic source reviews to {args.output}")


if __name__ == "__main__":
    main()
