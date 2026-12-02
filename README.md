# VR 사용자 경험 분석 및 UX 인사이트 도출

Meta Quest Store 사용자 리뷰를 기반으로 VR 콘텐츠의 장르별 사용자 경험을 분석한 NLP 연구입니다. 아주대학교 ITRC 참여 중 수행했으며, 연구 결과를 *Electronics*에 제1저자로 게재했습니다.

**Paper:** [Analyzing VR Game User Experience by Genre: A Text-Mining Approach on Meta Quest Store Reviews](https://doi.org/10.3390/electronics13193913) · Electronics 2024, 13(19), 3913

---

## 1. Project Overview

VR 콘텐츠는 장르별로 사용자에게 요구하는 움직임, 조작 방식, 몰입 경험이 다릅니다.

본 연구에서는 실제 사용자 리뷰를 바탕으로 장르별 주요 UX 특성을 비교하고, 반복적으로 나타나는 불편 요인과 개선 방향을 도출했습니다.

### Dataset

| 항목 | 내용 |
|---|---|
| Data Source | Meta Quest Store |
| VR Contents | 157개 |
| User Reviews | 115,531건 |
| Normalized Dataset | 327,320행 |
| Original Genres | 28개 |
| Representative Genres | 7개 |
| Language | English |
| Tools | Python, Selenium, BeautifulSoup |
| Analysis | EDA, Word2Vec, K-means, LDA |

> 327,320행은 하나의 콘텐츠가 여러 장르에 속하는 관계를 정규화한 결과이며, 원본 리뷰 건수와 구분됩니다.

---

## 2. Analysis Pipeline

```mermaid
flowchart TD
    A[Meta Quest Store] --> B[Web Crawling]
    B --> C[Data Normalization]
    C --> D[EDA & Text Preprocessing]
    D --> E[Word2Vec Embedding]
    E --> F[K-means Clustering]
    F --> G[LDA Topic Modeling]
    G --> H[UX Insights]

    D --> I[Baseline Analysis]
    I --> H
```

### Step 01. Data Collection & Normalization

- Selenium과 BeautifulSoup을 활용한 VR 콘텐츠 및 사용자 리뷰 수집
- Title, Genre, Rating, Review 기준 데이터 구조화
- 다중 장르 관계를 분석 가능한 행 단위로 변환
- 장르별 분석을 위한 데이터셋 구축

### Step 02. EDA & Text Preprocessing

- 장르별 콘텐츠 및 리뷰 분포 확인
- 평점과 리뷰 길이 등 기초 통계 분석
- 텍스트 노이즈 제거 및 소문자 변환
- Stopword 제거 및 Lemmatization
- 분석에 불필요한 토큰 정리

### Step 03. Word2Vec Embedding

사용자 리뷰에 등장하는 단어 간 문맥적 유사성을 분석하기 위해 Word2Vec을 활용했습니다.

단순 키워드 빈도뿐 아니라 의미적으로 유사한 표현을 함께 고려하여 후속 분석에 활용했습니다.

### Step 04. K-means Clustering

- 기존 28개 세부 장르의 특성 분석
- K-means 기반 장르 그룹화
- Silhouette Score를 이용한 군집 수 평가
- 7개 대표 장르를 기준으로 후속 UX 분석 수행

### Step 05. LDA Topic Modeling

- 대표 장르별 사용자 리뷰 토픽 추출
- Coherence 및 Perplexity 기반 토픽 수 검토
- 장르별 주요 키워드 및 반복되는 UX 이슈 분석
- 분석 결과를 바탕으로 개선 방향 정리

---

## 3. Key Findings

### Genre-specific UX Issues

| Genre | Key Findings |
|---|---|
| Shooting | VR 멀미, 이동 방식, 장르 고유 메커닉 |
| Music | 커스터마이징, 트래킹, 운동 효과 |
| Strategy | 핸드 트래킹, 정밀 제어, 시뮬레이션 경험 |
| Horror | 공간 제약, 공포 몰입, 시각적 품질 |
| Action | 도전 요소 및 몰입 경험 |
| Sports | 운동 현실감, 트래킹 정확도, 경쟁 요소 |
| Puzzle | 멀티플레이, 조작 방식, 스토리 몰입 |

### Genre Correlation

연구에서는 장르 간 사용자 리뷰 특성의 관계도 분석했습니다.

| Genre Pair | Correlation |
|---|---:|
| Music – Sports | +0.71 |
| Horror – Sports | -0.80 |

음악과 스포츠 장르는 신체활동 및 상호작용 측면에서 유사한 특성이 나타났으며, 호러와 스포츠 장르는 상대적으로 대조적인 리뷰 특성을 보였습니다.

### UX Improvement Directions

- **Motion Sickness:** 이동·시점 전환 방식 개선
- **Tracking Accuracy:** 손 및 컨트롤러 트래킹 안정성 강화
- **Interaction Design:** 장르별 조작 환경 최적화
- **Spatial Safety:** 실제 이용 공간과 몰입 경험의 균형 고려

위 개선 방향은 사용자 리뷰 분석에서 도출한 제안이며, 실제 서비스 개선 효과를 실험으로 검증한 결과는 아닙니다.

---

## 4. Portfolio Slides

연구 배경부터 데이터 처리, 모델링, 주요 결과까지 8장의 슬라이드로 정리했습니다.

### 01. Research Overview

![Research Overview](slides/1.png)

### 02. Data Collection & Normalization

![Data Collection](slides/2.png)

### 03. Text Preprocessing & Analysis Pipeline

![Analysis Pipeline](slides/3.png)

### 04. Genre Clustering

![Genre Clustering](slides/4.png)

### 05. Topic Modeling

![Topic Modeling](slides/5.png)

### 06. UX Insights

![UX Insights](slides/6.png)

### 07. Genre Affinity & UX Insights

![Genre Affinity](slides/7.png)

### 08. Research Outcomes

![Research Outcomes](slides/8.png)

> 슬라이드의 연구 수치와 평가 그래프는 게재 논문을 기준으로 정리했습니다.

---

## 5. Repository Structure

```text
itrc/
├── configs/            # 분석 설정
├── data/               # 데이터 디렉터리
├── docs/               # 분석 방법론 및 구현 문서
├── notebooks/          # EDA
├── scripts/            # 예제 데이터 생성
├── slides/             # 포트폴리오 슬라이드
├── src/
│   └── vrux/
│       ├── baseline.py # 빈도 기반 분석
│       ├── io.py       # 데이터 입출력 및 정규화
│       ├── text.py     # 텍스트 전처리
│       ├── modeling.py # Word2Vec / K-means / LDA
│       ├── explore.py  # EDA
│       ├── plots.py    # 분석 결과 시각화
│       └── cli.py      # 실행 인터페이스
├── tests/              # 단위 테스트
├── pyproject.toml
└── README.md
```

---

## 6. Getting Started

### Requirements

- Python 3.10+
- pandas / NumPy
- scikit-learn
- gensim
- NLTK
- matplotlib

### Installation

```bash
git clone https://github.com/yundongmin/itrc.git
cd itrc

python -m venv .venv
# PowerShell: .\.venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev]"
```

### Run Analysis

합성 예제 데이터로 분석 파이프라인을 실행할 수 있습니다. 아래 명령은 PowerShell에서도 그대로 실행됩니다.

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

---

## 7. Implementation Notes

공개 분석 패키지는 논문 방법론을 바탕으로 구성했습니다. 원본 리뷰와 크롤러는 포함하지 않으며, 합성 데이터는 실행 검증에 사용합니다. 공개 구현의 특성 구성과 설정값은 [구현 범위](docs/source_alignment.md)에 정리했습니다.

- 입력: `Title`, `Genre`, `Rating`, `Review` 열을 갖는 CSV
- `source_row`로 장르 확장 전 원본 행 추적, 군집 내 중복 리뷰 방지
- Word2Vec 의미 벡터와 콘텐츠 출현 특성을 결합한 장르 단위 군집화
- K 후보별 Silhouette Score 및 LDA 후보별 Coherence·Perplexity 저장
- 기본 토픽 선정: 최대 Coherence. 키워드 검토 후 `lda.fixed_topics`에서 군집별 토픽 수 지정 가능 (예: `{0: 3}`)
- 군집 ID는 실행별 결과에 따라 달라지므로 `genre_clusters.csv`를 먼저 확인
- `run_metadata.json`에 입력 SHA-256, 설정, 실행 환경 기록

| Output | 내용 |
|---|---|
| `profile.json`, `genre_counts.csv` | 입력 프로파일 및 장르 집계 |
| `top_terms_baseline.csv` | 단어·바이그램 기준선 |
| `genre_clusters.csv`, `silhouette.csv` | 군집 결과 및 후보 평가 |
| `lda_metrics.csv` | 후보 토픽 수별 지표 및 선택 여부 |
| `cluster_topic_overview.csv`, `topics.csv` | 최종 선택 지표 및 토픽 키워드 |
| `figures/` | 장르 분포·군집·토픽 평가 그래프 |

기본 설정은 `configs/default.yaml`에 있으며 변경한 설정은 `--config`로 전달합니다. WordNet 표제어 처리가 필요하면 `python -m nltk.downloader wordnet` 실행 후 `lemmatize: true`로 설정합니다.

---

## 8. Research Outcomes

**SCI(E) Journal Publication — First Author**

Dong-Min Yoon, Seung-Hyun Han, Inyoung Park, Tae-Sung Chung.

*Analyzing VR Game User Experience by Genre: A Text-Mining Approach on Meta Quest Store Reviews.*

Electronics, 2024, 13(19), 3913.

**Additional Achievement**
- BK21 우수논문상 수상

### Research Contribution

- 대규모 비정형 사용자 리뷰 데이터 수집 및 분석 데이터 구축
- 텍스트 전처리·임베딩·군집화·토픽 모델링 수행
- 장르별 사용자 경험 특성 및 주요 불편 요인 도출
- 분석 결과 해석 및 학술 논문 작성

---

## 9. Limitations & Future Work

본 연구는 Meta Quest Store의 특정 시점까지 수집된 영문 리뷰를 기반으로 분석했습니다.

향후에는 다음과 같은 확장을 고려할 수 있습니다.

- 신규 콘텐츠 및 최신 사용자 리뷰 반영
- 디바이스·평점 정보 등을 결합한 세부 분석
- 단순 통계 기반 분석과 토픽 모델링 결과 비교
- 실제 서비스 개선 전후의 사용자 경험 검증

---

## License

This project is licensed under the MIT License.

See [LICENSE](LICENSE) for details.

Original review data and third-party materials are subject to their respective usage rights.
