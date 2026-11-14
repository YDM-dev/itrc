
# VR 사용자 경험 분석 및 UX 인사이트 도출

**Published Paper:** [Analyzing VR Game User Experience by Genre: A Text-Mining Approach on Meta Quest Store Reviews](https://www.mdpi.com/2079-9292/13/19/3913)

**Journal:** Electronics, 2024, 13(19), 3913  
**DOI:** [10.3390/electronics13193913](https://doi.org/10.3390/electronics13193913)

### Analyzing VR Game User Experience by Genre

Meta Quest Store의 사용자 리뷰를 수집·정제하고, 텍스트 마이닝을 활용해 VR 콘텐츠의 장르별 사용자 경험(UX)을 분석한 연구 프로젝트입니다.

아주대학교 **대학ICT연구센터 육성지원사업(ITRC)** 참여 중 수행했으며, 연구 결과를 SCI(E) 학술지 *Electronics*에 제1저자로 게재했습니다.

**Paper:** [Analyzing VR Game User Experience by Genre: A Text-Mining Approach on Meta Quest Store Reviews](https://doi.org/10.3390/electronics13193913)

**Journal:** Electronics, 2024, 13(19), 3913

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

연구 배경부터 데이터 처리, 모델링, 주요 결과까지 7장의 슬라이드로 정리했습니다.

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

### 07. Research Outcomes

![Research Outcomes](slides/7.png)

> 슬라이드에 포함된 도식과 그래프는 포트폴리오 설명용으로 재구성한 자료입니다. 정량 결과 확인 시에는 게재 논문 원문을 기준으로 합니다.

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
python -m pip install -e ".[dev]"
```

### Run Analysis

합성 예제 데이터로 분석 파이프라인을 실행할 수 있습니다.

```bash
python scripts/make_demo_data.py --output data/raw/demo_reviews.csv

vrux eda \
  --input data/raw/demo_reviews.csv \
  --output reports/demo

vrux baseline \
  --input data/raw/demo_reviews.csv \
  --output reports/demo

vrux model \
  --input data/raw/demo_reviews.csv \
  --output reports/demo \
  --config configs/demo.yaml
```

### Tests

```bash
pytest -q
```

---

## 7. Implementation Notes

공개된 코드는 논문 연구 방법론을 바탕으로 분석 흐름을 모듈화한 재구현입니다.

데이터 처리, 기초 통계, 기준선 분석, 군집화 및 토픽 모델링 과정을 각각 분리했습니다.

특히 단순 빈도 분석을 기준선으로 두어 복잡한 분석 기법이 추가적인 해석 가치를 제공하는지 검토할 수 있도록 구성했습니다.

원본 리뷰 데이터는 포함하지 않았으며, 예제 데이터는 파이프라인 실행 확인용으로 사용합니다.

세부 구현 기준은 [Source Alignment](docs/source_alignment.md)에서 확인할 수 있습니다.

---

## 8. Research Outcomes

**SCI(E) Journal Publication — First Author**

Dong-Min Yoon, Seung-Hyun Han, Inyoung Park, Tae-Sung Chung.

*Analyzing VR Game User Experience by Genre: A Text-Mining Approach on Meta Quest Store Reviews.*

Electronics, 2024, 13(19), 3913.

**DOI:** https://doi.org/10.3390/electronics13193913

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
