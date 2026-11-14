# Published methods vs. this reconstruction

| Item | What the 2024 paper states | What this repository does |
| --- | --- | --- |
| Original schema | `Title`, `Genre`, `Rating`, `Review` | Requires the same four columns. `source_row` is created **inside the program** for lineage. |
| Data size | 157 titles, 115,531 source reviews, 327,320 genre-expanded rows | Recalculates from CSV. No paper-sized data shipped. |
| Genre expansion | Splits multi-genre titles to allow genre-level analysis | Splits comma-delimited labels with `.explode()`, preserving source row. |
| English preprocessing | noise/number/punctuation cleanup, lowercase, stopword removal, lemmatization, OOV handling | Simple fast tokenizer; optional WordNet lemmatization. Word2Vec `min_count` handles rare tokens. Not identical to an unspecified OOV token replacement policy. |
| Word embedding | Word2Vec | Corpus-trained skip-gram Word2Vec with explicit parameters in YAML (not original hyperparameter claims). |
| K-means | 28 fine genres grouped into 7 representative classes; silhouette chooses K | K-means on genre-level aggregates, using review text and title incidence. **Feature construction is not specified by the paper** and is an explicit assumption. |
| Cluster names | Inspect genre metadata, word clouds, representative comments | Emits numeric IDs; semantic names need manual review. |
| LDA topics | Topic counts from 2 to 14, evaluated by coherence and perplexity and manual inspection | Runs 2–14 by default; outputs both metrics; nominates highest-coherence candidate for subsequent manual review. |
| Similarity matrix | Genre-affinity matrix based on LDA topic keywords | Not recreated. Pairwise values in publication cannot be assumed to arise from generic cosine similarities. |
| Original numerical results | Specific publication figures and heatmaps | No invented outputs or hard-coded research results. Test outputs use synthetic examples only. |

**This distinction is essential for portfolio credibility.** Exact replication requires the original source dataset, specific feature encoding, preprocessing settings, and model hyperparameters.
