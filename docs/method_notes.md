# Method notes — decisions worth defending

This file is about tradeoffs, not a claim that a more complex pipeline is automatically better.

## 1. Could this have been done with simple frequency analysis?

For some questions, **yes**. Top terms and bigrams by genre are easy to explain, easy to audit, and often sufficient to locate obvious user complaints. That is why `vrux baseline` is a first-class command rather than a throwaway comparison.

The more complex path asks a somewhat different question: whether fine-grained genres can be grouped by language/title evidence, followed by topic extraction **within the resulting groups**. Whether that extra step is useful must be checked by reviewing group coherence and topic interpretability; it should not be inferred from the number of algorithms used.

## 2. What does K-means cluster here?

The **fine-grained genres**: a matrix shaped `number_of_genres × feature_dimensions`, not `number_of_review_rows × feature_dimensions`. In this reconstruction each genre combines a normalized mean of Word2Vec review embeddings (title-balanced) and a title-incidence vector. Because the paper does not specify the exact encoder, these weights are configuration values, not reported original hyperparameters.

The silhouette score only helps evaluate cluster separation under **this representation**. It cannot establish that K=7 has a unique semantic truth or generalizes to all VR platforms.

## 3. Why Word2Vec? Why not TF-IDF or a transformer?

Word2Vec provides a continuous word representation; related terms may share a neighborhood even when they are not identical tokens. In the 2024 paper it was part of an exploratory text-mining workflow. A bag-of-words or TF-IDF baseline is easier and could be sufficient for simple descriptive statistics. A transformer might help with more nuanced semantics, but it is not automatically justified for the research question without checking costs, interpretability, and comparative gains.

This repo trains Word2Vec on the **provided review corpus**; that is a reconstruction choice. Do not claim it matches the original model's initialization, training scheme, or weights.

## 4. Why LDA after clustering?

For each representative group, LDA summarizes repeated word co-occurrences as topics. It is useful for **exploratory interpretation**, not sentiment classification or prediction accuracy. A topic keyword list needs manual checking against review excerpts; there is no such thing as a directly measured “43.8% dissatisfaction rate” just because a topic has 43.8% model weight.

The publication tests 2–14 topics using coherence and perplexity. Here both metrics are exported, with coherence used to nominate an initial topic count. A manual topic review is still necessary.

## 5. Normalization: why can 115,531 source rows become 327,320 rows?

A single game may carry several genres. A source review is duplicated across **different genre memberships**, not discovered as a new opinion. `source_row` makes this lineage explicit. The code never deduplicates text blindly, because identical text is not proof that the same person posted the same review.

## 6. What counts as a credible conclusion?

- Baseline identifies high-frequency terms, and model topics are coherent and interpretable.
- Cluster names are assigned manually with representative genre/title/review evidence.
- Stable qualitative patterns survive modest changes in random seed or hyperparameters.
- The limitations remain stated: one platform, English reviews, historical snapshot, and potential dependence between expanded rows.
- Numerical values are shown **only when computed from authorized data** or explicitly cited as publication figures.

## Interview-ready answer, without embellishment

> 당시에는 28개 세부 장르를 사용자 리뷰 특성에 따라 묶고, 각 그룹의 주요 UX 주제를 해석하는 탐색적 연구를 목표로 했습니다. 다만 기본 불만 요인을 찾는 데에는 단순 키워드 빈도 분석만으로도 충분할 수 있다는 지적이 타당합니다. 그래서 재구현할 때는 빈도 분석을 기준선으로 두고, K-means와 LDA가 실제로 추가적인 해석 가치를 주는지 분리해서 확인하도록 정리했습니다. 모델의 복잡성이 결과의 우수성을 보장하지는 않는다고 생각합니다.
