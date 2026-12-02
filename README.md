
# VR User Experience Analysis

Meta Quest Store의 사용자 리뷰를 기반으로 VR 콘텐츠의 장르별 사용자 경험을 분석한 NLP 프로젝트입니다.

아주대학교 ITRC 연구과제 참여 중 수행했으며, 데이터 수집·정규화, 텍스트 임베딩, 장르 클러스터링 및 토픽 모델링을 통해 장르별 UX 특성을 분석했습니다.

- **Paper:** [Analyzing VR Game User Experience by Genre: A Text-Mining Approach on Meta Quest Store Reviews](https://doi.org/10.3390/electronics13193913)
- **Publication:** Electronics 2024, 13(19), 3913 — First Author
- **Portfolio:** [Project Slides](./slides/)

## Dataset

| Item | Description |
|---|---|
| Source | Meta Quest Store |
| VR Contents | 157 |
| User Reviews | 115,531 |
| Normalized Records | 327,320 |
| Original Genres | 28 |
| Representative Genres | 7 |
| Language | English |

다중 장르에 속하는 콘텐츠와 리뷰를 장르별 행 단위로 정규화했습니다.

## Analysis Pipeline

| Stage | Method |
|---|---|
| Data Collection | Selenium, BeautifulSoup |
| Preprocessing | Pandas, NLTK |
| Text Embedding | Word2Vec |
| Genre Clustering | K-means, Silhouette Score |
| Topic Modeling | LDA, Coherence, Perplexity |
| Visualization | Matplotlib |

## Implementation

- 다중 장르 데이터 정규화 및 원본 행 추적
- 텍스트 전처리 및 Word2Vec 임베딩
- 의미 벡터와 콘텐츠 출현 특성을 결합한 장르 군집화
- Silhouette Score 기반 군집 수 평가
- Coherence 및 Perplexity 기반 LDA 후보 모델 평가
- YAML 기반 실험 설정 및 토픽 수 지정
- 실험 메타데이터, 평가 지표 및 시각화 결과 저장
- Pytest 및 GitHub Actions 기반 자동 검증

## Repository Structure

```text
itrc/
├── .github/workflows/  # CI
├── configs/           # Model configurations
├── data/              # Input data
├── docs/              # Technical documentation
├── notebooks/         # EDA
├── scripts/           # Utility scripts
├── slides/            # Research portfolio
├── src/vrux/
│   ├── baseline.py
│   ├── cli.py
│   ├── explore.py
│   ├── io.py
│   ├── modeling.py
│   ├── plots.py
│   └── text.py
├── tests/
├── pyproject.toml
└── README.md
```

## Getting Started

### Installation

Python 3.10+

```bash
git clone https://github.com/yundongmin/itrc.git
cd itrc

python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

```bash
python -m pip install -e ".[dev]"
```

### Run Analysis

```bash
python scripts/make_demo_data.py --output data/raw/demo_reviews.csv

vrux eda --input data/raw/demo_reviews.csv --output reports/demo

vrux baseline --input data/raw/demo_reviews.csv --output reports/demo

vrux model --input data/raw/demo_reviews.csv --output reports/demo --config configs/demo.yaml
```

### Tests

```bash
pytest -q
```

## Outputs

| File | Description |
|---|---|
| profile.json | Dataset profile |
| genre_counts.csv | Genre distribution |
| genre_clusters.csv | Clustering results |
| silhouette.csv | Cluster evaluation |
| lda_metrics.csv | Topic model evaluation |
| topics.csv | Topic keywords |
| run_metadata.json | Experiment metadata |
| figures/ | Analysis visualizations |

실험 설정은 `configs/`에서 관리합니다. 공개 저장소에서는 합성 예제 데이터를 제공하며, 원본 리뷰 데이터와 수집 코드는 포함하지 않습니다.

## Research Outcomes

- 28개 세부 장르를 7개 대표 범주로 재분류
- 장르별 24개 UX 토픽 도출
- SCI(E) 학술지 Electronics 제1저자 논문 게재
- BK21 우수논문상 수상

연구 방법론과 상세 분석 결과는 [논문](https://doi.org/10.3390/electronics13193913) 및 [포트폴리오](./slides/)에서 확인할 수 있습니다.

## License

MIT License. See [LICENSE](./LICENSE).
