# Meta Quest VR User Experience: Text-Mining Study

A focused, reproducible Python project for exploring VR game reviews by genre. It includes a **direct frequency baseline** before the more elaborate **Word2Vec → genre-level K-means → LDA** workflow.

This repository is a **clean-room reconstruction for study and portfolio purposes**, **not** a recovered copy of the original source code, and **not** an exact numerical reproduction. The published paper does not disclose several implementation details (such as the numerical representation passed to K-means). Those choices are explicit here so that they can be challenged or replaced.

> Yoon, D.-M., Han, S.-H., Park, I., & Chung, T.-S. (2024). *Analyzing VR Game User Experience by Genre: A Text-Mining Approach on Meta Quest Store Reviews*. **Electronics, 13**(19), 3913. https://doi.org/10.3390/electronics13193913

한국어 안내: [README.ko.md](README.ko.md) · Method decisions: [docs/method_notes.md](docs/method_notes.md) · Source alignment: [docs/source_alignment.md](docs/source_alignment.md)

## Research question

Do the issues people mention in VR game reviews differ across genres? And does adding embeddings, clustering, and topic modeling provide enough information beyond a straightforward keyword-frequency analysis to justify the extra complexity?

## What is implemented

| Layer | Method | What it answers |
| --- | --- | --- |
| Data audit | Schema checks, missingness, ratings, title / genre counts | What was collected and how reliable is it? |
| Normalization | Split multi-label `Genre` cells into long-form rows | How does one review relate to multiple genres? |
| Baseline | Genre-wise token and bigram frequencies | What can we learn with minimal modeling? |
| Text representation | English cleanup, optional lemmatization, corpus-trained Word2Vec | Do contextual token relationships add useful structure? |
| Genre grouping | K-means on **genre-level** representations; silhouette sweep | Can 28 fine-grained genres be grouped into representative categories? |
| Topic modeling | Per-cluster LDA, coherence and held-out perplexity | Which recurring topics appear within each grouped genre? |
| Output | CSV/JSON analysis artifacts | Can another researcher inspect the result? |

**Important methodological distinction:** the paper groups **genres**, rather than applying K-means to 115,531 independent review labels and calling those seven genres. This reconstruction builds one feature vector **per fine-grained genre**, combining title incidence and review-text representations. That feature engineering is a documented reconstruction choice, not a claim about the original authors' exact implementation.

The paper describes 157 titles, 115,531 source reviews, 28 original genres, and 327,320 genre-expanded rows. Those are **published figures**, not pre-computed outputs in this repository. Your own run must generate its own counts. The 327,320 expanded rows are not 327,320 independent opinions: one source review may appear under more than one genre.

## Project layout

```text
meta-quest-vr-ux-analysis/
├── configs/default.yaml
├── data/
│   └── raw/                 # bring your own permitted CSV; gitignored
├── notebooks/01_eda.ipynb  # exploratory notebook; outputs cleared
├── scripts/make_demo_data.py
├── src/vrux/
│   ├── io.py               # schema validation + genre expansion
│   ├── text.py             # text normalization and tokenization
│   ├── explore.py          # EDA tables
│   ├── baseline.py         # unigram/bigram baseline
│   ├── modeling.py         # Word2Vec, genre clustering, LDA
│   └── cli.py              # commands and artifact export
├── tests/
└── reports/                 # generated; gitignored
```

## Quick start

```bash
python -m venv .venv
# Linux / macOS: source .venv/bin/activate
# Windows: .venv\Scripts\activate
python -m pip install -e ".[dev]"

python scripts/make_demo_data.py --output data/raw/demo_reviews.csv
vrux eda      --input data/raw/demo_reviews.csv --output reports/demo
vrux baseline --input data/raw/demo_reviews.csv --output reports/demo
vrux model    --input data/raw/demo_reviews.csv --output reports/demo --config configs/demo.yaml
pytest -q
```

The demo data is **synthetic and deliberately small**. It is for testing the pipeline; it must never be presented as Meta Quest data or used to reproduce the paper's findings.

To run with legitimately obtained reviews, create `data/raw/meta_quest_reviews.csv` with these **case-sensitive** columns:

```csv
Title,Genre,Rating,Review
Sample Game,"Action, Sports",4,"fun movement but tracking is not perfect"
Sample Game,"Action, Sports",3,"the controls feel awkward sometimes"
```

Optional `ReviewID` can be provided if the data has a documented stable review identifier; **the paper's listed schema has only `Title`, `Genre`, `Rating`, and `Review`**. The pipeline creates its own `source_row` for row-level lineage, does not invent original review IDs, and does **not** silently delete repeated review text. A reviewer can choose a deduplication rule only after validating what the duplicate means.

### Commands

```bash
vrux eda --input data/raw/meta_quest_reviews.csv --output reports/study
vrux baseline --input data/raw/meta_quest_reviews.csv --output reports/study
vrux model --input data/raw/meta_quest_reviews.csv --output reports/study \
  --config configs/default.yaml
```

Modeling is deliberately optional. Running the baseline alone may be sufficient for descriptive questions, and is much easier to audit.

With `lemmatize: true` in the config, download WordNet first:

```bash
python -m nltk.downloader wordnet
```

The default uses a fast English tokenizer and a standard stopword list to run without external downloads. OOV filtering is handled through Word2Vec's vocabulary (`min_count`), not by claiming an exact recreation of the paper's frequency/special-token policy.

## Generated artifacts

| File | Interpretation |
| --- | --- |
| `profile.json` | source review count, expanded row count, titles, genres, missingness |
| `genre_counts.csv` | frequency of genre-expanded rows (not unique users) |
| `ratings_by_genre.csv` | descriptive rating aggregates |
| `top_terms_baseline.csv` | per-genre common unigrams/bigrams (simple baseline) |
| `silhouette.csv` | K-means quality across candidate K values |
| `genre_clusters.csv` | fine-grained genre → cluster ID; IDs require **manual interpretation** |
| `lda_metrics.csv` | topic-number search, `c_v` coherence and held-out perplexity |
| `topics.csv` | cluster ID, selected topic, top terms and weights |
| `run_metadata.json` | settings and evidence of dataset size used |
| `figures/*.png` | computed genre counts, silhouette curve, and per-cluster LDA diagnostic figures |

### A note on cluster names

K-means creates cluster IDs such as `0`, `1`, `2`, not automatically meaningful labels like “Music” or “Horror”. The published paper names categories after inspecting underlying genre metadata, word clouds, and representative comments. Here, semantic names should be added **only after manually inspecting the output**. The original publication's seven labels are not automatically mapped onto arbitrary new clusters.

### A note on topic selection

The paper tests **2–14 LDA topics** and discusses a tradeoff between coherence, perplexity, and manual interpretability. This reference implementation reports both metrics and selects the highest-coherence candidate as an **initial recommendation**, **not** an assertion that this always matches the published chosen topic counts. Inspect the terms and representative documents before interpreting results. The held-out perplexity in this code depends on the reconstruction's train/test split.

## Why not just count keywords?

That was a fair question in the thesis defense. A frequency chart often answers the first question with less effort. Here it is deliberately treated as the **baseline**, not as something to dismiss.

Use the more involved models only if they yield clearer, stable, human-interpretable categories, and if they are worth the additional training, tuning, and explanation burden. The repository does **not** claim that Word2Vec + K-means + LDA is superior without comparative evidence. For the same reason, no invented accuracy scores, silhouette curves, topic proportions, or similarity matrix values are committed.

## Limits and research ethics

- Scope: English-language Meta Quest reviews from a historical collection (August 2023 in the paper).
- Reviews can reflect selection bias, platform changes, and reviewer-level dependence.
- Genre expansion preserves an intentional many-to-many association; expanded rows are not independent observations.
- Text themes are **not** direct measurements of user satisfaction, causality, or clinical effects.
- Text/vector processing and cluster hyperparameters here are explicitly **reconstruction assumptions**.
- This repository intentionally ships **no scraped reviews**. Use data only when collection, terms of service, copyright, and privacy requirements permit sharing or analysis.
- The paper's published `0.71` / `−0.80` genre affinity values are not recreated by the optional pipeline here; reproducing the paper's affinity-matrix definition would need more detail. **Do not fabricate a heatmap.**

## Reproducibility

Seed is set in the YAML. Word2Vec uses a single worker for more stable runs. Version ranges are specified in `pyproject.toml`. Exact numerical results can still vary between environments; record Python/library versions and the dataset hash when publishing an experiment.

## License

MIT applies to the **new source code in this repository**, not to the paper, figures, raw reviews, or third-party material.
