# Meta Quest VR 사용자 경험 분석 — 재구현 코드

이 저장소는 논문에서 소개한 **EDA → 데이터 정규화 → Word2Vec → 장르 단위 K-means → LDA 토픽 분석**을 공부하고 재현 실험하기 위한 코드입니다.

**원래 연구실에서 사용한 소스 코드를 복구한 것은 아닙니다.** 논문에 나오지 않는 입력 특성 구성과 파라미터는 재구현 기준을 별도로 명시했습니다. 분석 결과나 점수도 미리 만들어 넣지 않았습니다.

논문: **Yoon et al. (2024)**, *Analyzing VR Game User Experience by Genre: A Text-Mining Approach on Meta Quest Store Reviews*, *Electronics*, 13(19), 3913. [DOI](https://doi.org/10.3390/electronics13193913)

## 시작하기

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux / macOS: source .venv/bin/activate
python -m pip install -e ".[dev]"

python scripts/make_demo_data.py --output data/raw/demo_reviews.csv
vrux eda --input data/raw/demo_reviews.csv --output reports/demo
vrux baseline --input data/raw/demo_reviews.csv --output reports/demo
vrux model --input data/raw/demo_reviews.csv --output reports/demo --config configs/demo.yaml
pytest -q
```

`demo_reviews.csv`는 파이프라인 테스트용 **합성 데이터**이며, 논문 실험 데이터나 논문 결과가 아닙니다.

실제 데이터가 있다면 `Title, Genre, Rating, Review` 네 열을 가진 CSV로 준비하고 입력 경로만 바꾸면 됩니다. 원시 리뷰는 저작권·이용약관·개인정보 확인 없이 GitHub에 업로드하지 마세요.

## 간단한 분석부터 시작

1. `eda`: 데이터 건수와 결측치, 장르·평점 분포를 확인합니다.
2. `baseline`: 장르별 자주 등장한 단어·두 단어 묶음을 계산합니다. 이 단계만으로도 주요 불편을 설명할 수 있는지 검토합니다.
3. `model`: Word2Vec으로 리뷰를 표현하고 **세부 장르별** 표현을 만든 뒤, K-means로 장르를 묶고 각 군집의 리뷰에 LDA를 적용합니다.

논문 수치인 **원본 리뷰 115,531건 → 장르 단위 327,320행**은 다중 장르 관계를 펼친 결과이지, 서로 다른 이용자 의견이 327,320건이라는 뜻이 아닙니다.

논문은 **28개 세부 장르를 7개 그룹**으로 정리합니다. 현재 코드는 K를 직접 탐색하므로 여러분이 제공한 데이터에서 다른 K가 나올 수 있습니다. 7개로 맞춘 비교를 원하면 `configs/default.yaml`의 `fixed_k: 7`을 사용하되 이를 논문의 직접 재현이라고 표현하지 않아야 합니다.

## 파일 및 상세 설명

- 기본 데이터 확인: `notebooks/01_eda.ipynb`
- 모델 파이프라인: `src/vrux/modeling.py`
- 설정: `configs/default.yaml`
- 방법론 선택과 예상 면접 질문: [`docs/method_notes.md`](docs/method_notes.md)
- 논문에 명시된 사실과 재구현 가정의 차이: [`docs/source_alignment.md`](docs/source_alignment.md)
- 상세 실행·출력 파일 설명: [`README.md`](README.md)

**핵심 메시지:** 복잡한 모델을 쓰는 것 자체가 연구 성과는 아닙니다. 단순 빈도 분석을 기준선으로 두고, 군집화와 토픽 모델링이 추가적인 해석 근거를 주는지 비교하는 것이 더 설득력 있습니다.
